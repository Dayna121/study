import sqlite3

def create_table():
    conn = sqlite3.connect('db_shoes.db')
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
                                        idusers INTEGER PRIMARY KEY AUTOINCREMENT,
                                        role TEXT,
                                        fio TEXT,
                                        login TEXT,
                                        password TEXT
                                        )
    """)
    conn.commit()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
                                        article TEXT PRIMARY KEY,
                                        product_name TEXT,
                                        ed_izm TEXT,
                                        price INTEGER,
                                        provider TEXT,
                                        izgotovitel TEXT,
                                        category TEXT,
                                        skidka INTEGER,
                                        count INTEGER,
                                        opisanie TEXT,
                                        foto TEXT
                                        )
    """)
    conn.commit()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
                                        order_number INTEGER PRIMARY KEY AUTOINCREMENT,
                                        order_article TEXT,
                                        order_date DATE,
                                        delivery_date DATE,
                                        point_address TEXT,
                                        fio TEXT,
                                        code INTEGER,
                                        order_status TEXT
                                        )
    """)
    conn.commit()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS point (
                                        idpoint INTEGER PRIMARY KEY AUTOINCREMENT,
                                        address TEXT
                                        )
    """)
    conn.commit()
