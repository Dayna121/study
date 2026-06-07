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
with open('товары.csv', 'r', encoding= "utf-8") as f:
    tovars = f.read()
    #print(tovars)
    stroka = tovars.split('\n')
    #print(stroka)
    naimenovanie = {}
    first_str = True
    for strr in stroka:
        #print(strr)
        if first_str==True:
            first_str = False
        else:
            s = strr.split(';')
            naimenovanie['категория'] = s[0]
            naimenovanie['производитель'] = s[2]
            naimenovanie['артикул'] = s[1]
            #print(f"{naimenovanie['категория']} {naimenovanie['производитель']} ({naimenovanie['артикул']})")
with open('продажи.csv', 'r') as f2:

    prodaji = f2.read()
    stroka2 = prodaji.split('\n')
    #print(stroka2)
    proverka = True
    for str2 in stroka2:
        #print(str2)
        if proverka ==True:
            proverka = False
        else:
            s2 = str2.split(';')
            #print(s2)
            kol_vo = s2[1]
            chena = s2[2]
            summa = float(kol_vo) * float(chena)

                #print(f"Наименование товара: {naimenovanie['артикул']}, продано количества: {kol_vo}, по цене: {chena}, на сумму: {summa}")


