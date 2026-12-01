-- =============================================================================
-- Fase 1 · Migración 2: perfiles de usuario enlazados con Supabase Auth
-- =============================================================================

create table public.profiles (
  id               uuid primary key references auth.users (id) on delete cascade,
  display_name     text check (char_length(display_name) <= 80),
  avatar_path      text,
  role             public.user_role not null default 'user',

  -- Datos para el cálculo de TMB (Mifflin-St Jeor) y GET en la Fase 3.
  birth_date       date check (birth_date > date '1900-01-01' and birth_date < current_date),
  sex              public.biological_sex,
  height_cm        numeric(5,1) check (height_cm between 100 and 250),
  weight_kg        numeric(5,1) check (weight_kg between 30 and 350),
  activity_level   public.activity_level,
  goal             public.nutrition_goal not null default 'maintenance',
  meals_per_day    smallint not null default 4 check (meals_per_day between 2 and 6),
  default_servings smallint not null default 2 check (default_servings between 1 and 12),

  onboarding_completed boolean not null default false,
  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now()
);

comment on table public.profiles is 'Perfil 1:1 con auth.users. Datos personales y nutricionales del usuario.';

create trigger profiles_set_updated_at
  before update on public.profiles
  for each row execute function public.set_updated_at();

-- -----------------------------------------------------------------------------
-- Rol del usuario actual (security definer para no entrar en bucle con RLS)
-- -----------------------------------------------------------------------------
create or replace function public.current_user_role()
returns public.user_role
language sql
stable
security definer
set search_path = ''
as $$
  select coalesce(
    (select p.role from public.profiles p where p.id = auth.uid()),
    'user'::public.user_role
  );
$$;

create or replace function public.is_editor()
returns boolean
language sql
stable
security definer
set search_path = ''
as $$
  select public.current_user_role() in ('editor', 'admin');
$$;

-- Un usuario no puede ascenderse a sí mismo. Solo un admin (o el service_role,
-- que no tiene auth.uid()) puede cambiar el rol.
create or replace function public.protect_profile_role()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  if new.role is distinct from old.role
     and auth.uid() is not null
     and public.current_user_role() <> 'admin' then
    raise exception 'No tienes permiso para cambiar el rol de usuario'
      using errcode = '42501';
  end if;
  return new;
end;
$$;

create trigger profiles_protect_role
  before update on public.profiles
  for each row execute function public.protect_profile_role();

-- -----------------------------------------------------------------------------
-- Alta automática del perfil al registrarse (email, Google, Apple...)
-- -----------------------------------------------------------------------------
create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.profiles (id, display_name, avatar_path)
  values (
    new.id,
    coalesce(
      new.raw_user_meta_data ->> 'full_name',
      new.raw_user_meta_data ->> 'name',
      split_part(new.email, '@', 1)
    ),
    new.raw_user_meta_data ->> 'avatar_url'
  )
  on conflict (id) do nothing;
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();
