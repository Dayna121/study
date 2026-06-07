#https://promo.chibbis.ru/sushi-vidy
#https://dzen.ru/a/Won90_2WsfJxWQZu
# https://habr.com/ru/articles/305926/

import sqlite3 as sql
import os
from os import listdir

db = sql.connect('database.db')
cursor = db.cursor()
shushi = ["Макидзуси", "Хосомаки", "Футомаки", "Урамаки", "Нигири", "Тэмпура"]
folder_dir = "C:Users\PycharmProjects\Project_sait\static\pic"
# cursor.execute('''CREATE TABLE IF NOT EXISTS SHUSHI(
#      "id INTEGER"
#     "sushi TEXT"
#      )
#      ''')
cursor.execute("CREATE TABLE IF NOT EXISTS sushi ("
                         "id INTEGER PRIMARY KEY AUTOINCREMENT,"
                         "category_name TEXT NOT NULL"
                         "pic TEXT NOT NULL"
                         ")")
for pics in os.listdir(folder_dir):
    if (pics.endswith(".png")):
        cursor.execute('INSERT INTO sushi pic VALUES (?)', (pics,))

for s in shushi:
    cursor.execute('INSERT INTO sushi (category_name) VALUES (?)',(s,))



# https://www.geeksforgeeks.org/how-to-iterate-through-images-in-a-folder-python/
#    shushi = ["Макидзуси", "Хосомаки", "Футомаки", "Урамаки", "Нигири", "Тэмпура"]
#     for s in shushi:
#         print(s)
# connection = sql.connect(dbname)


# добавление записи в таблицу


# db = sql.connect('basedata.db') #(важно)!!! создание установки соединения с БД , создает? файл basedata.db
# cursor = db.cursor() #(важно)!!! создание объекта курсора для перемещения по БД
#
# #СОЗДАНИЕ ТАБЛИЦЫ
# cursor.execute('''
# CREATE TABLE IF NOT EXISTS Users (
# id INTEGER PRIMARY KEY,
# email TEXT NOT NULL,
# age INTEGER
# )
# ''')




#c t i e u - есть ли эта таблица, если нет то создает
#INTEGER PRIMARY KEY - главный ключ (уникальный числовой индификатор записи таблицы бд)
#TEXT NOT NULL - не должно быть пустым
#PRIMARY KEY AUTOINCREMENT - ключ который дает значение от 0 до бесконечности. (то есть сам пишет айдишники)
#INTEGER CHECK (age >= 0) - Оно позволяет указать, что значение в определённом столбце должно удовлетворять логическому (истинному) выражению. Например, чтобы потребовать положительные цены на товары
#users - имя таблицы

# Мы по сути говорим питону:
#
# Подключись к базе данных 'my_database.db'
#
# Если таблица не существует (NOT EXISTS), то создай таблицу с названием "Users"
#
# Если таблица существует (EXISTS), то пропускай создание таблиц.
#
# Создай данные id как 'INTEGER', сделав первичным ключом.
#
# Создай username, email и без NULL (чтобы не был пустым)
#
# Сохрани изменение и закрой соединение.
#
# Описание основных типов данных SQLite
# SQLite поддерживает различные типы данных, которые могут использоваться при создании таблиц. Основные типы данных включают:
#
# INTEGER: Целые числа.
#
# TEXT: Текстовые данные.
#
# REAL: Числа с плавающей запятой.
#
# BLOB: Двоичные данные.







# db.commit() #сохранение изменения
# db.close()#(важно)!!!
#









