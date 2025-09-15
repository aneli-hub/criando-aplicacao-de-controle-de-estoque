# ui/users_view.py
import tkinter as tk
from tkinter import ttk, messagebox
from services.auth_service import signup, require_admin, session

class UsersFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=8)
        if not require_admin():
            ttk.Label(self, text="Acesso negado. Somente administradores.").pack()
            return

        ttk.Label(self, text="Novo Usuário").grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0,6))
        ttk.Label(self, text="Usuário*").grid(row=1, column=0, sticky=tk.W)
        self.ent_user = ttk.Entry(self)
        self.ent_user.grid(row=1, column=1, sticky=tk.EW)

        ttk.Label(self, text="Senha*").grid(row=2, column=0, sticky=tk.W)
        self.ent_pass = ttk.Entry(self, show='*')
        self.ent_pass.grid(row=2, column=1, sticky=tk.EW)

        ttk.Label(self, text="Perfil").grid(row=3, column=0, sticky=tk.W)
        self.cmb_role = ttk.Combobox(self, values=['user','admin'], state='readonly')
        self.cmb_role.set('user')
        self.cmb_role.grid(row=3, column=1, sticky=tk.EW)

        btn = ttk.Button(self, text="Cadastrar", command=self._create)
        btn.grid(row=4, column=0, columnspan=2, sticky=tk.EW, pady=8)

        self.columnconfigure(1, weight=1)

    def _create(self):
        u = self.ent_user.get().strip()
        p = self.ent_pass.get().strip()
        r = self.cmb_role.get().strip()
        if not u or not p:
            messagebox.showwarning("Campos obrigatórios", "Usuário e senha são obrigatórios.")
            return
        try:
            uid = signup(u, p, r)
            messagebox.showinfo("OK", f"Usuário criado (ID {uid}).")
            self.ent_user.delete(0, tk.END)
            self.ent_pass.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Erro", str(e))
