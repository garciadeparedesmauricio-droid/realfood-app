import Link from "next/link";
import {
  CalendarDays,
  Camera,
  Leaf,
  LineChart,
  LogIn,
  LogOut,
  ScanBarcode,
  Search,
  ShoppingCart,
  User,
} from "lucide-react";

import { Button, buttonVariants } from "@/components/ui/button";
import { createClient } from "@/lib/supabase/server";

export async function SiteHeader() {
  const supabase = await createClient();
  const {
    data: { user },
  } = await supabase.auth.getUser();

  return (
    <header className="sticky top-0 z-40 border-b bg-background/90 backdrop-blur">
      <div className="mx-auto flex h-14 max-w-5xl items-center justify-between px-4">
        <Link href="/" className="flex items-center gap-2 font-semibold">
          <Leaf className="size-5 text-primary" aria-hidden />
          Realfood
        </Link>
        <nav className="flex items-center gap-1">
          <Link
            href="/recetas"
            className={buttonVariants({ variant: "ghost", size: "sm" })}
          >
            <Search aria-hidden />
            <span className="sr-only sm:not-sr-only">Recetas</span>
          </Link>
          <Link
            href="/escaner"
            className={buttonVariants({ variant: "ghost", size: "sm" })}
          >
            <ScanBarcode aria-hidden />
            <span className="hidden md:inline">Escáner</span>
            <span className="sr-only md:hidden">Escáner de productos</span>
          </Link>
          {user && (
            <>
              <Link
                href="/receta-con-fotos"
                className={buttonVariants({ variant: "ghost", size: "sm" })}
              >
                <Camera aria-hidden />
                <span className="hidden md:inline">Con fotos</span>
                <span className="sr-only md:hidden">Receta con fotos</span>
              </Link>
              <Link
                href="/plan"
                className={buttonVariants({ variant: "ghost", size: "sm" })}
              >
                <CalendarDays aria-hidden />
                <span className="hidden md:inline">Mi plan</span>
                <span className="sr-only md:hidden">Mi plan</span>
              </Link>
              <Link
                href="/compra"
                className={buttonVariants({ variant: "ghost", size: "sm" })}
              >
                <ShoppingCart aria-hidden />
                <span className="hidden md:inline">Compra</span>
                <span className="sr-only md:hidden">Lista de la compra</span>
              </Link>
              <Link
                href="/seguimiento"
                className={buttonVariants({ variant: "ghost", size: "sm" })}
              >
                <LineChart aria-hidden />
                <span className="hidden md:inline">Seguimiento</span>
                <span className="sr-only md:hidden">Seguimiento</span>
              </Link>
              <Link
                href="/perfil"
                className={buttonVariants({ variant: "ghost", size: "sm" })}
              >
                <User aria-hidden />
                <span className="sr-only">Mi perfil</span>
              </Link>
            </>
          )}
          {user ? (
            <form action="/auth/signout" method="post">
              <Button variant="ghost" size="sm" type="submit">
                <LogOut aria-hidden />
                <span className="sr-only sm:not-sr-only">Salir</span>
              </Button>
            </form>
          ) : (
            <Link
              href="/login"
              className={buttonVariants({ variant: "outline", size: "sm" })}
            >
              <LogIn aria-hidden />
              Entrar
            </Link>
          )}
        </nav>
      </div>
    </header>
  );
}
