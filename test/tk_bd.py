import sqlite3
from tk_excel import import_products


connection = sqlite3.connect('excel.db')
cursor = connection.cursor()
# Включаем поддержку внешних ключей
cursor.execute("PRAGMA foreign_keys = ON")


# Создаем таблицу продуктов
cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    articul TEXT PRIMARY KEY,
    naimenovanie TEXT,
    edenica_ismerenia TEXT,
    cena INTEGER,
    postav TEXT,
    proisvod TEXT,
    categoria_tovar TEXT,
    skidka INTEGER,
    kol_vo_sklad INTEGER,
    opisania_tovar TEXT,
    photo TEXT
)
''')

#Создаем таблицу пользователей
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        role_user TEXT,
        FIO TEXT NOT NULL,
        login TEXT NOT NULL,
        password TEXT 
    )
''')

#Создаем таблицу ПВЗ
cursor.execute('''

    CREATE TABLE IF NOT EXISTS orders(
        id_order INTEGER,
        articul_order TEXT,
        date_order TEXT,
        date_dostavka TEXT,
        adres_pvz INTEGER,
        FIO_users TEXT,
        code_take TEXT,
        status_order TEXT
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS pvz(
        number_pvz INTEGER,
        adress_pvz TEXT
    )
    ''')
# Сохраняем изменения и закрываем соединение
connection.commit()
connection.close()