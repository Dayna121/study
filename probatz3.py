def func_tovars():
    with open("C:\\Users\\Home\\Desktop\\Сделанные программы для колледжа\\товары.csv", 'r', encoding= "utf-8") as f:
        tovars = f.read()
        stroki = tovars.split('\n')
        first_stroka = True
        naimenovanie = {}
        for stroka in stroki:
            if first_stroka == True:
                first_stroka = False
            else:
                strr = stroka.split(';')
                artikul = strr[1]
                kategoria = strr[0]
                proizvoditel = strr[2]
                naimenovanie[artikul] = f"{kategoria} {proizvoditel} ({artikul})"
                #print(naimenovanie[artikul])
def func_prodaji():

    with open('продажи.csv', 'r') as f2:
        prodaji = f2.read()
        stroki2 = prodaji.split('\n')
        first_stroka = True
        for stroka2 in stroki2:
            if first_stroka == True:
                first_stroka = False
            else:
                strr2 = stroka2.split(';')
                artikul2 = strr2[0]
                kol_vo = strr2[1]
                cena = strr2[2]
                summa = float(kol_vo) * float(cena)
                print(f"Наименование товара: {naimenovanie[artikul2]},  продано количества: {kol_vo}, по цене: {cena}, на сумму: {summa}")

func_tovars()
func_prodaji()