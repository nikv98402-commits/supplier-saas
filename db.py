import sqlite3

def get_connection():
    return sqlite3.connect("database.db", check_same_thread=False)


def init_db():
    conn = get_connection()
    c = conn.cursor()

    # пользователи
    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    # сценарии
    c.execute("""
    CREATE TABLE IF NOT EXISTS scenarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        name TEXT,
        data TEXT
    )
    """)

    conn.commit()
    conn.close()