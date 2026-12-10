"use client";

import { useActionState } from "react";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { deleteAccount, type DeleteAccountState } from "./actions";

export function DeleteAccountForm() {
  const [state, action, pending] = useActionState<DeleteAccountState, FormData>(
    deleteAccount,
    {},
  );

  return (
    <form action={action} className="space-y-3">
      <label htmlFor="confirm" className="block text-sm font-medium">
        Escribe <strong>ELIMINAR</strong> para confirmar
      </label>
      <Input id="confirm" name="confirm" autoComplete="off" required />
      {state.error && (
        <p role="alert" className="text-sm text-destructive">
          {state.error}
        </p>
      )}
      <Button type="submit" variant="destructive" disabled={pending}>
        {pending ? "Eliminando…" : "Eliminar mi cuenta y mis datos"}
      </Button>
    </form>
  );
}
