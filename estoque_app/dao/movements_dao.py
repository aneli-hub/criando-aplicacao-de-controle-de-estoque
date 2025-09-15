# dao/movements_dao.py
import datetime
from db import get_conn

def add_movement(product_id: int, type_: str, quantity: int, user_id: int, note: str | None = None):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO movements (product_id,type,quantity,user_id,note,created_at) VALUES (?,?,?,?,?,?)",
            (product_id, type_, quantity, user_id, note or '', datetime.datetime.utcnow().isoformat())
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()
