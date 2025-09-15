# ui/login_view.py
import tkinter as tk
from tkinter import ttk, messagebox
from services.auth_service import login, session

class LoginWindow(tk.Toplevel):
    def __init__(self, master, on_success):
        super().__init__(master)
        self.title("Login - Controle de Estoque")
        self.geometry("360x180")
        self.resizable(False, False)

        frm = ttk.Frame(self, padding=12)
        frm.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frm, text="Usuário:").grid(row=0, column=0, sticky=tk.W)
        self.ent_user = ttk.Entry(frm)
        self.ent_user.grid(row=0, column=1, sticky=tk.EW)

        ttk.Label(frm, text="Senha:").grid(row=1, column=0, sticky=tk.W)
        self.ent_pass = ttk.Entry(frm, show="*")
        self.ent_pass.grid(row=1, column=1, sticky=tk.EW)

        frm.columnconfigure(1, weight=1)

        btn = ttk.Button(frm, text="Entrar", command=lambda: self._do_login(on_success))
        btn.grid(row=2, column=0, columnspan=2, pady=10, sticky=tk.EW)

        self.bind('<Return>', lambda e: self._do_login(on_success))

    def _do_login(self, on_success):
        u = self.ent_user.get().strip()
        p = self.ent_pass.get().strip()
        if not u or not p:
            messagebox.showwarning("Atenção", "Informe usuário e senha.")
            return
        if login(u, p):
            messagebox.showinfo("Bem-vindo", f"Login realizado: {session.current_user.username}")
            on_success()
            self.destroy()
        else:
            messagebox.showerror("Erro", "Credenciais inválidas.")
