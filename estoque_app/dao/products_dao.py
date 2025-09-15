# dao/products_dao.py
import datetime
from db import get_conn

def create_product(name: str, sku: str, price: float, quantity: int, min_quantity: int):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO products (name,sku,price,quantity,min_quantity,created_at,is_active) VALUES (?,?,?,?,?,?,1)",
            (name, sku, price, quantity, min_quantity, datetime.datetime.utcnow().isoformat())
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()

def update_product(id: int, name: str, price: float, min_quantity: int):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "UPDATE products SET name=?, price=?, min_quantity=? WHERE id=?",
            (name, price, min_quantity, id)
        )
        conn.commit()
    finally:
        conn.close()

def list_products():
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT id, name, sku, price, quantity, min_quantity FROM products WHERE is_active=1 ORDER BY name;")
        return cur.fetchall()
    finally:
        conn.close()

def get_product(id: int):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT id, name, sku, price, quantity, min_quantity FROM products WHERE id=?", (id,))
        return cur.fetchone()
    finally:
        conn.close()

def adjust_stock(product_id: int, delta_qty: int):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT quantity FROM products WHERE id=?", (product_id,))
        row = cur.fetchone()
        if row is None:
            raise ValueError("Produto não encontrado.")
        q = row[0]
        newq = q + delta_qty
        if newq < 0:
            raise ValueError("Estoque insuficiente para saída.")
        cur.execute("UPDATE products SET quantity=? WHERE id=?", (newq, product_id))
        conn.commit()
        return newq
    finally:
        conn.close()
