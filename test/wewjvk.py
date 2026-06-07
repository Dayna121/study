import sqlite3

from datetime import datetime
from openpyxl import load_workbook


# ------------------------------
# 1. Загрузка данных из Excel
# ------------------------------

def load_orders(file_path):
    wb = load_workbook(file_path, data_only=True)
    ws = wb.active
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    orders = []
    for row in rows:
        order_id = row[0]
        raw_articles = row[1]  # строка вида "А112Т4, 2, F635R4, 2"
        order_date = row[2]
        delivery_date = row[3]
        point_id = row[4]
        client_fio = row[5]
        pickup_code = row[6]
        status = row[7]
        # парсинг артикулов и количеств
        items = []
        if raw_articles:
            parts = [p.strip() for p in str(raw_articles).split(',')]
            for i in range(0, len(parts), 2):
                if i + 1 < len(parts):
                    article = parts[i]
                    try:
                        qty = int(float(parts[i + 1]))
                    except:
                        qty = 0
                    items.append((article, qty))
        orders.append({
            'order_id': order_id,
            'order_date': order_date,
            'delivery_date': delivery_date,
            'point_id': point_id,
            'client_fio': client_fio,
            'pickup_code': pickup_code,
            'status': status,
            'items': items
        })
    return orders


def load_points(file_path):
    wb = load_workbook(file_path, data_only=True)
    ws = wb.active
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    points = []
    for row in rows:
        point_id = row[0]
        address = row[1]
        points.append((point_id, address))
    return points


def load_products(file_path):
    wb = load_workbook(file_path, data_only=True)
    ws = wb.active
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    products = []
    for row in rows:
        product = {
            'article': row[0],
            'name': row[1],
            'unit': row[2],
            'price': row[3],
            'supplier': row[4],
            'manufacturer': row[5],
            'category': row[6],
            'discount': row[7],
            'stock': row[8],
            'description': row[9],
            'photo': row[10]
        }
        products.append(product)
    return products


def load_users(file_path):
    wb = load_workbook(file_path, data_only=True)
    ws = wb.active
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    users = []
    for row in rows:
        role = row[0]
        full_name = row[1]
        login = row[2]
        password = row[3]
        users.append((role, full_name, login, password))
    return users


# ------------------------------
# 2. Создание базы данных (SQLite) в 3НФ
# ------------------------------

def create_db():
    conn = sqlite3.connect('store.db')
    cursor = conn.cursor()

    # Таблица пунктов выдачи
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Points (
            point_id INTEGER PRIMARY KEY,
            address TEXT NOT NULL
        )
    ''')

    # Таблица товаров
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Products (
            article TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            unit TEXT,
            price REAL,
            supplier TEXT,
            manufacturer TEXT,
            category TEXT,
            discount REAL,
            stock INTEGER,
            description TEXT,
            photo TEXT
        )
    ''')

    # Таблица пользователей (сотрудники + авторизованные клиенты)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            full_name TEXT NOT NULL,
            login TEXT UNIQUE,
            password TEXT
        )
    ''')

    # Таблица заказов (ссылается на пункты и на сотрудника, оформившего заказ)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Orders (
            order_id INTEGER PRIMARY KEY,
            order_date TEXT,
            delivery_date TEXT,
            point_id INTEGER,
            employee_id INTEGER,
            pickup_code TEXT,
            status TEXT,
            FOREIGN KEY (point_id) REFERENCES Points(point_id),
            FOREIGN KEY (employee_id) REFERENCES Users(user_id)
        )
    ''')

    # Таблица составов заказов (связь many-to-many)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS OrderItems (
            order_id INTEGER,
            product_article TEXT,
            quantity INTEGER NOT NULL,
            PRIMARY KEY (order_id, product_article),
            FOREIGN KEY (order_id) REFERENCES Orders(order_id),
            FOREIGN KEY (product_article) REFERENCES Products(article)
        )
    ''')

    conn.commit()
    return conn


# ------------------------------
# 3. Вставка данных
# ------------------------------

def insert_points(conn, points):
    cursor = conn.cursor()
    for point_id, address in points:
        cursor.execute('INSERT OR REPLACE INTO Points (point_id, address) VALUES (?, ?)', (point_id, address))
    conn.commit()


def insert_products(conn, products):
    cursor = conn.cursor()
    for p in products:
        cursor.execute('''
            INSERT OR REPLACE INTO Products 
            (article, name, unit, price, supplier, manufacturer, category, discount, stock, description, photo)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (p['article'], p['name'], p['unit'], p['price'], p['supplier'], p['manufacturer'],
              p['category'], p['discount'], p['stock'], p['description'], p['photo']))
    conn.commit()


def insert_users(conn, users):
    cursor = conn.cursor()
    for role, full_name, login, password in users:
        cursor.execute('''
            INSERT OR IGNORE INTO Users (role, full_name, login, password)
            VALUES (?, ?, ?, ?)
        ''', (role, full_name, login, password))
    conn.commit()


def insert_orders_and_items(conn, orders, users_map):
    cursor = conn.cursor()
    for order in orders:
        # получить employee_id по ФИО
        employee_id = users_map.get(order['client_fio'])
        if employee_id is None:
            # если сотрудник не найден – пропускаем или добавляем как неизвестного
            employee_id = None

        # преобразование дат (обработка ошибок)
        def parse_date(date_val):
            if not date_val:
                return None
            if isinstance(date_val, datetime):
                return date_val.strftime('%Y-%m-%d')
            # пробуем разные форматы
            for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d', '%d.%m.%Y'):
                try:
                    dt = datetime.strptime(str(date_val), fmt)
                    return dt.strftime('%Y-%m-%d')
                except:
                    continue
            return None  # не удалось распознать

        order_date = parse_date(order['order_date'])
        delivery_date = parse_date(order['delivery_date'])

        cursor.execute('''
            INSERT OR REPLACE INTO Orders
            (order_id, order_date, delivery_date, point_id, employee_id, pickup_code, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (order['order_id'], order_date, delivery_date, order['point_id'],
              employee_id, order['pickup_code'], order['status']))

        # вставка позиций заказа
        for article, qty in order['items']:
            cursor.execute('''
                INSERT OR REPLACE INTO OrderItems (order_id, product_article, quantity)
                VALUES (?, ?, ?)
            ''', (order['order_id'], article, qty))
    conn.commit()


# ------------------------------
# 4. Основной блок
# ------------------------------

def main():
    # Загрузка данных
    orders = load_orders('import/orders_import.xlsx')
    points = load_points('import/points_import.xlsx')
    products = load_products('import/products_import.xlsx')
    users_data = load_users('import/users_import.xlsx')

    # Создание БД
    conn = create_db()

    # Вставка справочников
    insert_points(conn, points)
    insert_products(conn, products)
    insert_users(conn, users_data)

    # Создаём словарь ФИО -> user_id для сотрудников (роли: Администратор, Менеджер)
    cursor = conn.cursor()
    cursor.execute("SELECT user_id, full_name FROM Users WHERE role IN ('Администратор', 'Менеджер')")
    users_map = {row[1]: row[0] for row in cursor.fetchall()}

    # Вставка заказов
    insert_orders_and_items(conn, orders, users_map)

    conn.close()
    print("База данных успешно создана в файле store.db в третьей нормальной форме.")


if __name__ == '__main__':
    main()
