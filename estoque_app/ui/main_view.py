# ui/main_view.py
import tkinter as tk
from tkinter import ttk
from services.auth_service import session, require_admin
from ui.products_view import ProductsFrame
from ui.users_view import UsersFrame

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Controle de Estoque")
        self.geometry("900x520")
        self._build_menu()
        self.container = ttk.Frame(self, padding=6)
        self.container.pack(fill=tk.BOTH, expand=True)
        self.show_products()

    def _build_menu(self):
        menubar = tk.Menu(self)

        m_prod = tk.Menu(menubar, tearoff=0)
        m_prod.add_command(label="Produtos", command=self.show_products)
        menubar.add_cascade(label="Estoque", menu=m_prod)

        if require_admin():
            m_user = tk.Menu(menubar, tearoff=0)
            m_user.add_command(label="Cadastrar Usuário", command=self.show_users)
            menubar.add_cascade(label="Usuários", menu=m_user)

        m_sess = tk.Menu(menubar, tearoff=0)
        m_sess.add_command(label=f"Logado: {session.current_user.username if session.current_user else '-'}")
        menubar.add_cascade(label="Sessão", menu=m_sess)

        self.config(menu=menubar)

    def _set_frame(self, frame):
        for w in self.container.winfo_children():
            w.destroy()
        frame.pack(fill=tk.BOTH, expand=True)

    def show_products(self):
        self._set_frame(ProductsFrame(self.container))

    def show_users(self):
        self._set_frame(UsersFrame(self.container))
