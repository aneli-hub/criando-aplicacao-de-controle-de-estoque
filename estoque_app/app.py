# app.py
from db import init_db
from ui.main_view import MainWindow
from ui.login_view import LoginWindow
import tkinter as tk

def main():
    init_db()

    root = MainWindow()

    def on_login_success():
        root.deiconify()

    root.withdraw()  # esconde até logar
    LoginWindow(root, on_success=on_login_success)

    root.mainloop()

if __name__ == '__main__':
    main()
