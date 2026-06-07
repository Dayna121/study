try:
    f = open('c:\\py\\new.txt','r')
    # что-то делаем с файлои: читаем/записываем и т. д.
    stroki = f.readlines()
    print(stroki)
except:
    print("такого файла нет - запишем эту ошибку в log")
finally:
      f.close()

for s in stroki:
    print(s.strip())

# удаление незначащих символов вначале строки и в вконце строки
# stroka.strip()

# Разделить строку
stroka = "I;want;talk"
razdelitel = ";"
newPer = stroka.split("razdelitel")
print(newPer)


# Наименование;Количество;Цена
# Лыжи;100;4000
# Коньки;200;3000
# Санки;300;2000
# Сноуборд;400;1000