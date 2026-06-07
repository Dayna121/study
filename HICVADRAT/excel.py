# from openpyxl import load_workbook
#
# wb = load_workbook('hicvadrat.xlsx')
# ws = wb.active
# rows = ws.rows
#
#
#
# # data = []
# #
# # # n = 4
# # for row in rows:
# #     row_list = []
# #     for cell in row:
# #         # print(cell.value, end = ' ')
# #         if cell.value is not None:
# #             row_list.append(cell.value)
# #     print(row_list)
import pandas as pd

import sqlite3
#https://sky.pro/wiki/python/chtenie-konkretnykh-listov-excel-s-pomoschyu-pandas-v-python/
# data = pd.read_excel('hicvadrat.xlsx', sheet_name=['Лист1', 'Лист2', 'Лист3'])
# print(data)
def main():
    xlsx = pd.ExcelFile('hicvadrat.xlsx')

    sheet1_df = xlsx.parse('Лист1')
    sheet2_df = xlsx.parse('Лист2')
    sheet3_df = xlsx.parse('Лист3')
    print(sheet1_df)

def sql_tables():
    connection = sqlite3.connect('hicvadrat.db')
    cursor = connection.cursor()


    cursor.execute('''
    CREATE TABLE IF NOT EXISTS List1 (
    id INTEGER PRIMARY KEY,
    data_list1 TEXT,
    B_list1 INTEGER,
    C_list1 INTEGER
    )
    ''')

    connection.commit()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS List2 (
    id INTEGER PRIMARY KEY,
    data_list2 TEXT,
    B_list2 INTEGER,
    )
    ''')
    connection.commit()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS List3 (
    id INTEGER PRIMARY KEY,
    data_list3 TEXT,
    B_list3 INTEGER,
    )
    ''')
    connection.commit()

    connection.close()

def insert_tables():
    connection = sqlite3.connect('hicvadrat.db')
    cursor = connection.cursor()

    # Добавляем нового пользователя
    cursor.execute('INSERT INTO List1 () VALUES ()', ())

    # Сохраняем изменения и закрываем соединение
    connection.commit()
    connection.close()

main()