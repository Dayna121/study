#  файл товары.csv содержит описание товарных карточек: одна строка, это одна карточка)
# файл продажи.csv содержит данные о продажах: одна строка, это одна операция продажи, одного товара
# проанализировать оба файла
#
# Задание 2
# 1. Вывести в консоль сумму продаж по категориям и рассчитать процент от общих продаж, например:
#
# Категория: звуковая карта; сумма продаж 100,50 (42%)
# Категория: 3G / LTE модемы; сумма продаж 315,22 (58%)
with open('товары.csv', 'r', encoding= "utf-8") as f:
    tovars = f.read()
    stroki = tovars.split('\n')
    first = True
    for stroka in stroki:
        if first == True:
            first = False
        else:
            strok = stroka.split(';')
            kategoria = strok[0]
    with open('продажи.csv', 'r') as f2:
        prodaji = f2.read()
        stroki2 = prodaji.split('\n')
        first2 = True
        for stroka2 in stroki2:
            if first2 == True:
                first2 = False
            else:
                strok2 = stroka2.split(';')
                kol_vo = strok2[1]
                cena = strok2[2]
                summa = float(kol_vo) * float(cena)
                procent = (int(kol_vo) * int(cena)) / 100
                print(f"Категория: {kategoria}; сумма продаж {summa} ({int(procent)}%)")
