# services/stock_service.py
from dao.products_dao import adjust_stock, get_product
from dao.movements_dao import add_movement

def stock_in(product_id: int, qty: int, user_id: int, note: str | None = None):
    if qty <= 0:
        raise ValueError("Quantidade deve ser positiva.")
    newq = adjust_stock(product_id, qty)
    add_movement(product_id, 'IN', qty, user_id, note)
    return newq

def stock_out(product_id: int, qty: int, user_id: int, note: str | None = None):
    if qty <= 0:
        raise ValueError("Quantidade deve ser positiva.")
    newq = adjust_stock(product_id, -qty)
    add_movement(product_id, 'OUT', qty, user_id, note)
    return newq

def is_low_stock(product_row) -> bool:
    # product_row: (id, name, sku, price, quantity, min_quantity)
    return product_row[4] < product_row[5]
