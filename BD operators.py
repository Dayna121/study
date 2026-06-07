# импорт библиотеки для работы с БД
import sqlite3 as sql

# основные комманды
def part1(dbname):
    # установка соединения с БД
    connection = sql.connect(dbname)

    # создание объекта курсора для перемещения по БД
    cursor = connection.cursor()

    # -----------
    # РАБОТА С БД
    # -----------

    # закрытие объекта курсора
    cursor.close()

    # закрытие соединения с БД
    connection.close()

# создание таблицы
def part2(dbname):
    # установка соединения с БД
    connection = sql.connect(dbname)

    # создание объекта курсора для перемещения по БД
    cursor = connection.cursor()

    # -----------
    # РАБОТА С БД
    # -----------
    # запрос БД
    command_create_fio_db = ("CREATE TABLE IF NOT EXISTS fio ("
                             "id INTEGER PRIMARY KEY AUTOINCREMENT,"
                             "name TEXT NOT NULL,"
                             "familyname TEXT NOT NULL,"
                             "lastname TEXT NOT NULL,"
                             "age INTEGER CHECK (age >= 0)"
                             ")")

    # запуск запроса
    cursor.execute(command_create_fio_db)
    connection.commit()
    # -----------

    # закрытие объекта курсора
    cursor.close()

    # закрытие соединения с БД
    connection.close()

# добавление записи в таблицу
def part3(dbname):
    # установка соединения с БД
    connection = sql.connect(dbname)

    # создание объекта курсора для перемещения по БД
    cursor = connection.cursor()

    # -----------
    # РАБОТА С БД
    # -----------

    # подготовка данных
    human = ('Петя', 'Петров', 'Иванович', 25)

    # запрос БД
    request_human = 'INSERT INTO fio (name, familyname, lastname, age) VALUES (?, ?, ?, ?)'

    # запуск запроса
    # cursor.execute(request_human, ("John", "Malkovich", "Ivanovich", 55)) # тоже правильно
    cursor.execute(request_human, human)
    connection.commit()

    # -----------

    # закрытие объекта курсора
    cursor.close()

    # закрытие соединения с БД
    connection.close()

# чтение записей из таблицы
def part4(dbname):
    # установка соединения с БД
    connection = sql.connect(dbname)

    # создание объекта курсора для перемещения по БД
    cursor = connection.cursor()

    # -----------
    # РАБОТА С БД
    # -----------

    # запрос БД
    request_read_fio = "SELECT * FROM fio"

    # запуск запроса
    cursor.execute(request_read_fio)

    # выборка данных из курсора
    data = cursor.fetchall()

    # работа с полученными данными
    print(data)

    for row in data:
        print(row)
    # -----------

    # закрытие объекта курсора
    cursor.close()

    # закрытие соединения с БД
    connection.close()

# изменение записи в таблице
def part5(dbname):
    # установка соединения с БД
    connection = sql.connect(dbname)

    # создание объекта курсора для перемещения по БД
    cursor = connection.cursor()

    # -----------
    # РАБОТА С БД
    # -----------

    # подготовка данных
    id_poisk = 1
    new_age = 40

    # запрос БД
    request_update_age = "UPDATE fio SET age = ? WHERE id = ?"

    # запуск запроса
    cursor.execute(request_update_age, (new_age, id_poisk))
    connection.commit()
    # -----------

    # закрытие объекта курсора
    cursor.close()

    # закрытие соединения с БД
    connection.close()

# удаление записи в таблице
def part6(dbname):
    # установка соединения с БД
    connection = sql.connect(dbname)

    # создание объекта курсора для перемещения по БД
    cursor = connection.cursor()

    # -----------
    # РАБОТА С БД
    # -----------

    # подготовка данных
    id_ForDelete = 1

    # запрос БД
    request_delete = "DELETE FROM fio WHERE id = ?"

    # запуск запроса
    cursor.execute(request_delete, (id_ForDelete, ))
    connection.commit()
    # -----------

    # закрытие объекта курсора
    cursor.close()

    # закрытие соединения с БД
    connection.close()

# part1('dbname.db') # основные комманды
part2('dbname1.db') # создание таблицы
# part3('dbname1.db') # добавление записи в таблицу
# part4('dbname1.db') # чтение записей из таблицы
# part5('dbname1.db') # изменение записи в таблице
# part6('dbname1.db') # удаление записи в таблице







