import sqlite3
import openpyxl
from datetime import datetime
from tkinter import messagebox


def get_table(table):
    conn = sqlite3.connect('database/db_shoes.db')
    cursor = conn.cursor()
    cursor.execute(F"SELECT * FROM {table}")
    result = cursor.fetchall()
    conn.close()
    return result


def authorize(login, password):
    conn = sqlite3.connect('database/db_shoes.db')
    cursor = conn.cursor()
    cursor.execute("SELECT role, fio FROM users WHERE login=? AND password=?", (login, password))
    result = cursor.fetchall()
    if len(result) < 1:
        result = [('Гость', 'Без имени')]
    conn.close()
    return result


def open_file(file):
    wb = openpyxl.load_workbook(file) # Открытие рабочего файла
    sh = wb.active # Получаем активный лист

    data = []
    for row in sh.iter_rows(min_row=2):  # Пропускаем заголовок
        row_list = []
        for cell in row:
            if cell.value is not None:
                if isinstance(cell.value, datetime):  # если переменная является датой
                    row_list.append(cell.value.strftime('%d.%m.%Y'))
                else:
                    row_list.append(cell.value)
            else:
                row_list.append('')
        data.append(row_list)
    return data


def add_product(tree, add_edit=()):
    conn = sqlite3.connect('database/db_shoes.db')
    cursor = conn.cursor()

    if add_edit == ():  # если мы НЕ добавляем и не изменяем товар
        try:
            output = open_file('import/products_import.xlsx')
        except FileNotFoundError:
            messagebox.showwarning("Импорт товаров", 'Файл "products_import.xlsx" не найден')
            return
    else:
        output = add_edit

    for product in output:
        cursor.execute(
            """
            INSERT INTO products (article,
                                  product_name,
                                  ed_izm,
                                  price,
                                  provider,
                                  izgotovitel,
                                  category,
                                  skidka,
                                  count,
                                  opisanie,
                                  foto)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(article) DO UPDATE SET
                article = excluded.article,
                product_name = excluded.product_name,
                ed_izm = excluded.ed_izm,
                price = excluded.price,
                provider = excluded.provider,
                izgotovitel = excluded.izgotovitel,
                category = excluded.category,
                skidka = excluded.skidka,
                count = excluded.count,
                opisanie = excluded.opisanie,
                foto = excluded.foto
            """, product
        )
        conn.commit()

    conn.close()

    tree.delete(*tree.get_children())
    for data in get_table('products'):
        tree.insert("", 'end', values=data)

    messagebox.showinfo("Импорт товаров", "Товары успешно добавлены/обновлены")


def add_order(tree, add_edit=()):
    conn = sqlite3.connect('database/db_shoes.db')
    cursor = conn.cursor()

    if add_edit == ():  # если мы НЕ добавляем и не изменяем заказ
        try:
            output = open_file('import/orders_import.xlsx')
        except FileNotFoundError:
            messagebox.showwarning("Импорт заказов", 'Файл "orders_import.xlsx" не найден')
            return
    else:
        output = add_edit

    for order in output:
        cursor.execute(
            """
            INSERT INTO orders (order_number,
                                order_article,
                                order_date,
                                delivery_date,
                                point_address,
                                fio,
                                code,
                                order_status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(order_number) DO UPDATE SET
                order_number = excluded.order_number,
                order_article = excluded.order_article,
                order_date = excluded.order_date,
                delivery_date = excluded.delivery_date,
                point_address = excluded.point_address,
                fio = excluded.fio,
                code = excluded.code,
                order_status = excluded.order_status
            """, order
        )
        conn.commit()

    conn.close()

    tree.delete(*tree.get_children())
    for data in get_table('orders'):
        tree.insert("", 'end', values=data)

    messagebox.showinfo("Импорт заказов", "Заказы успешно добавлены/обновлены")


def add_point(tree):
    conn = sqlite3.connect('database/db_shoes.db')
    cursor = conn.cursor()

    try:
        output = open_file('import/points_import.xlsx')
    except FileNotFoundError:
        messagebox.showwarning("Импорт пунктов выдачи", 'Файл "points_import.xlsx" не найден')
        return

    for point in output:
        cursor.execute(
            """
            INSERT INTO points (id, address)
            VALUES (?, ?)
            ON CONFLICT(id) DO UPDATE SET
                id = excluded.id,
                address = excluded.address
            """, point
        )
        conn.commit()

    conn.close()

    tree.delete(*tree.get_children())
    for data in get_table('points'):
        tree.insert("", 'end', values=data)

    messagebox.showinfo("Импорт пунктов выдачи", "Пункты выдачи успешно добавлены/обновлены")


def add_user(tree):
    conn = sqlite3.connect('database/db_shoes.db')
    cursor = conn.cursor()

    try:
        output = open_file('import/users_import.xlsx')
    except FileNotFoundError:
        messagebox.showwarning("Импорт пользователей", 'Файл "users_import.xlsx" не найден')
        return

    for user in output:
        cursor.execute(
            """
            INSERT INTO users (role, fio, login, password)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(login) DO UPDATE SET
                role = excluded.role,
                fio = excluded.fio,
                login = excluded.login,
                password = excluded.password
            """, user
        )
        conn.commit()

    conn.close()

    tree.delete(*tree.get_children())
    for data in get_table('users'):
        tree.insert("", 'end', values=data)

    messagebox.showinfo("Импорт пользователей", "Пользователи успешно добавлены/обновлены")


def delete_data(tree, table, cell):
    conn = sqlite3.connect('database/db_shoes.db')
    cursor = conn.cursor()
    sql_req = ""

    if table == 'products':
        sql_req = F"DELETE FROM {table} WHERE article=?"
    elif table == 'orders':
        sql_req = F"DELETE FROM {table} WHERE order_number=?"

    cursor.execute(sql_req, (cell,))

    conn.commit()
    conn.close()

    tree.delete(*tree.get_children())
    for data in get_table(table):
        tree.insert("", 'end', values=data)
