#spis = { ['артикул'] : ['2334949', ...], ['кол-во] : ['10', '11' ...], [цена] : [2000, ...]}
def Naimenovanie():
    slovar1 = {}
    # Наименование товара имеет формат: "{категория} {производитель} ({артикул})"
    with open('товары.csv', 'r', encoding= "utf-8") as f:
        content = f.read()
    stroka_split = content.split("\n")
    # { 'категория' : [...] ...}

    firstStroka = True
    for spis in stroka_split:
        if firstStroka == True:
            firstStroka = False
        else:
            if not spis.strip() == "":
                SplitSpis = spis.split(';')
                naimenovanie = f"{SplitSpis[0]} {SplitSpis[2]} ({SplitSpis[1]})"
                slovar1[SplitSpis[1]] = naimenovanie
        #print(naimenovanie)
    # print(slovar1)
    return slovar1

def Zadanie1():
    slovar2 = Naimenovanie()

    # Задание 1
    # Вывести в консоль сколько какого товара продавалось для каждого знач(наименование, количество, цена, сумма)
    with open('продажи.csv', 'r') as f:
        file = f.read()
    stroka_split = file.split("\n")

    #print(stroka_split)
    firstStroka = True

    for spis in stroka_split:

        if firstStroka:  # обрабатываем заголовки файла
            # print('Вход по первому условию')
            firstStroka = False
        else:
            # print('Вход по второму условию')
            if not spis.strip() == "":
                SplitSpis2 = spis.split(';')
                #print(SplitSpis2)
                #kolichestvoANDprice = f"{SplitSpis2[1]} {SplitSpis2[2]}"
                #print(kolichestvoANDprice)
                slovar2[SplitSpis2[1]] = SplitSpis2[2]
                kolvo = float(SplitSpis2[1])
                price = float(SplitSpis2[2])
                summa = kolvo * price
                naimenovanie = slovar2[SplitSpis2[0]]
                stroka = f"Наименование товара: {naimenovanie}, продано количества: {kolvo}, по цене: {price}, на сумму: {summa}"

                print(stroka)
                #print(summa)
    #print(slovar2)

#вспомнить модули
Zadanie1()
