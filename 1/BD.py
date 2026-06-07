import sqlite3
def create_table():
    conn = sqlite3.connect('siteBD3.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            familia TEXT,
            name TEXT,
            lastname TEXT,
            age INTEGER
        )
    ''')
    conn.commit()
    conn.close()

create_table()

def add_user(familia, name, lastname, age):
    conn = sqlite3.connect('siteBD3.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO users (familia, name, lastname, age) VALUES (?, ?, ?, ?)
    ''', (familia, name, lastname, age))
    conn.commit()
    conn.close()

def saveIntoBD(familia, name, lastname, age):
    print(familia, name, lastname, age)
    add_user(familia, name, lastname, age)

def get_all_users():
    conn = sqlite3.connect('siteBD3.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users')
    users = cursor.fetchall()  # Получаем всех пользователей
    conn.close()
    return users

def deleteId(id):
    connection = sqlite3.connect('siteBD3.db')
    cursor = connection.cursor()
    request_delete = "DELETE FROM users WHERE id = ?"
    cursor.execute(request_delete, (id, ))
    connection.commit()
    cursor.close()
    connection.close()







