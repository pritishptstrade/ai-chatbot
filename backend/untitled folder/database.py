import sqlite3

def connect():
    return sqlite3.connect("users.db")

def create_table():
    conn = connect()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT,
        password TEXT
    )
    """)
    conn.close()