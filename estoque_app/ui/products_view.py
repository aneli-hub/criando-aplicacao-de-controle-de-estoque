# ui/products_view.py
import tkinter as tk
from tkinter import ttk, messagebox
from dao.products_dao import create_product, list_products, update_product
from services.stock_service import is_low_stock

class ProductsFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, padding=8)
        self._build_form()
        self._build_table()
        self.refresh()

    def _build_form(self):
        self.columnconfigure(5, weight=1)

        ttk.Label(self, text="Nome*").grid(row=0, column=0, sticky=tk.W)
        self.ent_name = ttk.Entry(self)
        self.ent_name.grid(row=0, column=1, sticky=tk.EW)

        ttk.Label(self, text="SKU*").grid(row=0, column=2, sticky=tk.W)
        self.ent_sku = ttk.Entry(self)
        self.ent_sku.grid(row=0, column=3, sticky=tk.EW)

        vcmd_int = (self.register(self._only_int), '%P')
        vcmd_float = (self.register(self._only_float), '%P')

        ttk.Label(self, text="Preço*").grid(row=1, column=0, sticky=tk.W)
        self.ent_price = ttk.Entry(self, validate='key', validatecommand=vcmd_float)
        self.ent_price.grid(row=1, column=1, sticky=tk.EW)

        ttk.Label(self, text="Qtd Inicial*").grid(row=1, column=2, sticky=tk.W)
        self.ent_qty = ttk.Entry(self, validate='key', validatecommand=vcmd_int)
        self.ent_qty.grid(row=1, column=3, sticky=tk.EW)

        ttk.Label(self, text="Qtd Mínima*").grid(row=1, column=4, sticky=tk.W)
        self.ent_min = ttk.Entry(self, validate='key', validatecommand=vcmd_int)
        self.ent_min.grid(row=1, column=5, sticky=tk.EW)

        btn_add = ttk.Button(self, text="Cadastrar", command=self._create)
        btn_add.grid(row=0, column=4, columnspan=1, sticky=tk.EW, padx=6)

        btn_upd = ttk.Button(self, text="Atualizar Selecionado", command=self._update_selected)
        btn_upd.grid(row=0, column=5, sticky=tk.EW)

    def _build_table(self):
        cols = ('id','name','sku','price','quantity','min_quantity')
        self.tree = ttk.Treeview(self, columns=cols, show='headings', height=12)
        for c, label in zip(cols, ['ID','Nome','SKU','Preço','Qtd','Mín']):
            self.tree.heading(c, text=label)
        self.tree.grid(row=2, column=0, columnspan=6, sticky=tk.NSEW, pady=8)
        self.rowconfigure(2, weight=1)

        self.tree.tag_configure('low', background='#ffcccc')  # destaque baixo estoque

    def refresh(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for row in list_products():
            tag = ('low',) if is_low_stock(row) else ()
            self.tree.insert('', tk.END, values=row, tags=tag)

    def _only_int(self, proposed: str):
        return proposed == '' or proposed.isdigit()

    def _only_float(self, proposed: str):
        if proposed == '':
            return True
        try:
            float(proposed)
            return True
        except ValueError:
            return False

    def _create(self):
        name = self.ent_name.get().strip()
        sku = self.ent_sku.get().strip()
        price = self.ent_price.get().strip()
        qty = self.ent_qty.get().strip()
        qmin = self.ent_min.get().strip()

        if not all([name, sku, price, qty, qmin]):
            messagebox.showwarning("Campos obrigatórios", "Preencha todos os campos marcados com *.")
            return
        try:
            pid = create_product(name, sku, float(price), int(qty), int(qmin))
            messagebox.showinfo("OK", f"Produto cadastrado (ID {pid}).")
            self.refresh()
        except Exception as e:
            messagebox.showerror("Erro", str(e))

    def _update_selected(self):
        sel = self.tree.focus()
        if not sel:
            messagebox.showwarning("Seleção", "Selecione um produto na lista.")
            return
        row = self.tree.item(sel, 'values')
        pid, name, sku, price, qty, qmin = row
        name2 = self.ent_name.get().strip() or name
        price2 = self.ent_price.get().strip() or price
        min2 = self.ent_min.get().strip() or qmin
        try:
            update_product(int(pid), name2, float(price2), int(min2))
            messagebox.showinfo("OK", "Produto atualizado.")
            self.refresh()
        except Exception as e:
            messagebox.showerror("Erro", str(e))
