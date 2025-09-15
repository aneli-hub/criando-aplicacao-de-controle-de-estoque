# db.py
import sqlite3, os, datetime
from security import hash_password

DB_PATH = os.path.join(os.path.dirname(__file__), 'estoque.db')

DDL = [
    """
    CREATE TABLE IF NOT EXISTS users (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      username TEXT NOT NULL UNIQUE,
      password_hash BLOB NOT NULL,
      password_salt BLOB NOT NULL,
      role TEXT NOT NULL CHECK(role IN ('admin','user')),
      is_active INTEGER NOT NULL DEFAULT 1,
      created_at TEXT NOT NULL
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS products (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT NOT NULL,
      sku TEXT NOT NULL UNIQUE,
      price REAL NOT NULL CHECK(price >= 0),
      quantity INTEGER NOT NULL CHECK(quantity >= 0),
      min_quantity INTEGER NOT NULL CHECK(min_quantity >= 0),
      created_at TEXT NOT NULL,
      is_active INTEGER NOT NULL DEFAULT 1
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS movements (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      product_id INTEGER NOT NULL,
      type TEXT NOT NULL CHECK(type IN ('IN','OUT')),
      quantity INTEGER NOT NULL CHECK(quantity > 0),
      user_id INTEGER NOT NULL,
      note TEXT,
      created_at TEXT NOT NULL,
      FOREIGN KEY(product_id) REFERENCES products(id),
      FOREIGN KEY(user_id) REFERENCES users(id)
    );
    """,]

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys = ON;')
    return conn

def init_db():
    conn = get_conn()
    try:
        cur = conn.cursor()
        for stmt in DDL:
            cur.execute(stmt)
        conn.commit()
        cur.execute("SELECT COUNT(*) FROM users;")
        n = cur.fetchone()[0]
        if n == 0:
            ph, salt = hash_password('admin')
            cur.execute(
                "INSERT INTO users (username,password_hash,password_salt,role,is_active,created_at)
                 VALUES (?,?,?,?,?,?)",
                ('admin', ph, salt, 'admin', 1, datetime.datetime.utcnow().isoformat())
            )
            conn.commit()
    finally:
        conn.close()
