import openpyxl
from datetime import datetime, date   # добавлен date
#import sys

def import_products(filepath):
    try:
        wb = openpyxl.load_workbook(filepath)
    except FileNotFoundError:
        print(f"Ошибка: файл {filepath} не найден")
        return []
    except Exception as e:
        print(f"Ошибка при открытии файла: {e}")
        return []

    sh = wb.active
    data = []

    for row in sh.iter_rows(min_row=2):  # пропускаем заголовок
        row_list = []
        for cell in row:
            value = cell.value
            if value is not None:
                # проверяем на любую дату (и datetime, и date)
                if isinstance(value, str):
                    value = value.replace('\xa0', ' ')
                if isinstance(value, datetime):
                    row_list.append(value.strftime('%d.%m.%Y'))
                elif isinstance(value, date):   # для случаев, где только дата
                    row_list.append(value.strftime('%d.%m.%Y'))
                else:
                    row_list.append(value)
            else:
                row_list.append('')   # пустая строка для None
        data.append(row_list)

    return data

# использование
data = import_products("import/products_import.xlsx")
print(data)


def import_users(filepath):
    try:
        wb = openpyxl.load_workbook(filepath)
    except FileNotFoundError:
        print(f"Ошибка: файл {filepath} не найден")
        return []
    except Exception as e:
        print(f"Ошибка при открытии файла: {e}")
        return []

    sh = wb.active
    data2 = []

    for row in sh.iter_rows(min_row=2):  # пропускаем заголовок
        row_list = []
        for cell in row:
            value = cell.value
            if value is not None:
                # проверяем на любую дату (и datetime, и date)
                if isinstance(value, str):
                    value = value.replace('\xa0', ' ')
                if isinstance(value, datetime):
                    row_list.append(value.strftime('%d.%m.%Y'))
                elif isinstance(value, date):   # для случаев, где только дата
                    row_list.append(value.strftime('%d.%m.%Y'))
                else:
                    row_list.append(value)
            else:
                row_list.append('')   # пустая строка для None
        data2.append(row_list)

    return data2

# использование
data2 = import_users("import/users_import.xlsx")
print(data2)

def import_orders(filepath):
    try:
        wb = openpyxl.load_workbook(filepath)
    except FileNotFoundError:
        print(f"Ошибка: файл {filepath} не найден")
        return []
    except Exception as e:
        print(f"Ошибка при открытии файла: {e}")
        return []

    sh = wb.active
    data3 = []

    for row in sh.iter_rows(min_row=2):  # пропускаем заголовок
        row_list = []
        for cell in row:
            value = cell.value
            if value is not None:
                # проверяем на любую дату (и datetime, и date)
                if isinstance(value, str):
                    value = value.replace('\xa0', ' ')
                if isinstance(value, datetime):
                    row_list.append(value.strftime('%d.%m.%Y'))
                elif isinstance(value, date):   # для случаев, где только дата
                    row_list.append(value.strftime('%d.%m.%Y'))
                else:
                    row_list.append(value)
            else:
                row_list.append('')   # пустая строка для None
        data3.append(row_list)

    return data3

# использование
data3 = import_orders("import/orders_import.xlsx")
print(data3)

def import_points(filepath):
    try:
        wb = openpyxl.load_workbook(filepath)
    except FileNotFoundError:
        print(f"Ошибка: файл {filepath} не найден")
        return []
    except Exception as e:
        print(f"Ошибка при открытии файла: {e}")
        return []

    sh = wb.active
    data4 = []

    for row in sh.iter_rows(min_row=2):  # пропускаем заголовок
        row_list = []
        for cell in row:
            value = cell.value
            if value is not None:
                # проверяем на любую дату (и datetime, и date)
                if isinstance(value, str):
                    value = value.replace('\xa0', ' ')
                if isinstance(value, datetime):
                    row_list.append(value.strftime('%d.%m.%Y'))
                elif isinstance(value, date):   # для случаев, где только дата
                    row_list.append(value.strftime('%d.%m.%Y'))
                else:
                    row_list.append(value)
            else:
                row_list.append('')   # пустая строка для None
        data4.append(row_list)

    return data4

# использование
data4 = import_points("import/points_import.xlsx")
print(data4)
