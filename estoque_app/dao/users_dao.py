# dao/users_dao.py
import datetime
from db import get_conn

class User:
    def __init__(self, id, username, role, is_active, created_at):
        self.id = id
        self.username = username
        self.role = role
        self.is_active = is_active
        self.created_at = created_at

def find_by_username(username: str):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute("SELECT id, username, password_hash, password_salt, role, is_active, created_at FROM users WHERE username=?", (username,))
        row = cur.fetchone()
        return row
    finally:
        conn.close()

def create_user(username: str, password_hash: bytes, password_salt: bytes, role: str = 'user'):
    conn = get_conn()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO users (username,password_hash,password_salt,role,is_active,created_at) VALUES (?,?,?,?,?,?)",
            (username, password_hash, password_salt, role, 1, datetime.datetime.utcnow().isoformat())
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()
