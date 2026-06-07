# файл товары.csv содержит описание товарных карточек: одна строка, это одна карточка)
# файл продажи.csv содержит данные о продажах: одна строка, это одна операция продажи, одного товара
# проанализировать оба файла
# Наименование товара имеет формат: "{категория} {производитель} ({артикул})"
#
# Задание 1
# Вывести в консоль сколько какого товара продавалось (наименование, количество, цена, сумма)
#
# Пример:
# Наименование товара: 346276, продано количества: 32.0, по цене: 6400.0, на сумму: 204800.0
# Наименование товара: 1183114, продано количества: 33.0, по цене: 6600.0, на сумму: 217800.0
# Наименование товара: 682349, продано количества: 17.0, по цене: 3400.0, на сумму: 57800.0
# Наименование товара: 618977, продано количества: 16.0, по цене: 3200.0, на сумму: 51200.0
#артикул ключ
#tovars = None
with open('товары.csv', 'r', encoding= "utf-8") as f:
    tovars = f.read()
    stroka = tovars.split('\n')
    # kategoria = {}
    # proizvoditel = {}
    # naimenovanie = {}
    # artikul_slovar = {}
    naimenovanie = {}
    first_str = True
    for strr in stroka:
        if first_str==True:
            first_str = False
        else:
            s = strr.split(';')
            artikul = s[1]
            kategoria = s[0]
            proizvoditel = s[2]
            # artikul_slovar[artikul] = s[1]
            # naimenovanie['kategoria'] = kategoria
            # naimenovanie['proizvoditel'] = proizvoditel
            naimenovanie[artikul] = f"{kategoria} {proizvoditel} ({artikul})"
print(naimenovanie)
with open('продажи.csv', 'r') as f2:
    prodaji = f2.read()
    stroka2 = prodaji.split('\n')

    proverka = True
    for str2 in stroka2:
        #print(str2)
        if proverka ==True:
            proverka = False
        else:
            s2 = str2.split(';')
            #print(s2)
            artikul2 = s2[0]
            kol_vo = s2[1]
            chena = s2[2]
            summa = float(kol_vo) * float(chena)
            print(f"Наименование товара: {naimenovanie[artikul2]}, продано количества: {kol_vo}, по цене: {chena}, на сумму: {summa}")


