#Задание 2
# 1. Вывести в консоль сумму продаж по категориям и рассчитать процент от общих продаж, например:
#
# Категория: звуковая карта; сумма продаж 100,50 (42%)
# Категория: 3G / LTE модемы; сумма продаж 315,22 (58%)

def categoria():
    with open('товары.csv', 'r', encoding="utf-8") as f:
        content = f.read()
    stroka_split = content.split("\n")
    kategoria = {}
    firstStroka = True
    for spis in stroka_split:
        if firstStroka == True:
            firstStroka = False
        else:
            SplitSpis = spis.split(';')
            articul = SplitSpis[1]
            kategoria[articul] = SplitSpis[0]
    print(kategoria)

    return kategoria


# slov = categoria()
# print(slov)
#categoria()

def Summa():

    kategoria2 = categoria()



    with open('продажи.csv', 'r') as f:
        file = f.read()
    stroka_split = file.split("\n")
    firstStroka = True
    kolvo1 = {}
    price1 = {}

    resume = {}

    for spis in stroka_split:

        if firstStroka:  # обрабатываем заголовки файла
            firstStroka = False
        else:
            if not spis.strip() == "":
                SplitSpis2 = spis.split(';')

                #print(SplitSpis2)
                # artikul = SplitSpis2[0]
                # # kolvo1[artikul] = SplitSpis2[1]
                # # price1[artikul] = SplitSpis2[2]
                #
                # count = float(SplitSpis2[1])
                # price = float(SplitSpis2[2])
                # summa = count * price
                # category = kategoria2[artikul]
                # prodaji = summa / 100

                #print('category =',category,' summa =',summa)

                # дописать добавление в словарь resume

    # print('kolvo1',kolvo1)
    # print('price1', price1)

    #             summ1 = float(kolvo1['356165']) * float(price1['356165'])
    #             prodaji1 = summ1 / 100
    # # print(kategoria2['356165'])
    # # print(kategoria2['519416'])
    #             vivodModemi1 = f"Категория : {kategoria2['356165']}; сумма продаж {summ1} ({prodaji1}) "
    #             # print(vivodModemi1)
categoria()
#Summa()