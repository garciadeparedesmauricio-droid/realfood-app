import Link from "next/link";
import { Leaf, LogIn, LogOut, Search } from "lucide-react";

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
            Recetas
          </Link>
          {user ? (
            <form action="/auth/signout" method="post">
              <Button variant="ghost" size="sm" type="submit">
                <LogOut aria-hidden />
                Salir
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
