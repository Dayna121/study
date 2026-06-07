#обработать данные + посчитать  кол во наименования + вписать в файл(распарсить)
try:
    f = open('C:\\Users\\User1\\Desktop\\wi\\new_tov.txt','r')
    # что-то делаем с файлои: читаем/записываем и т. д.
    stroki = f.readlines()

except:
    print("такого файла нет - запишем эту ошибку в log")
finally:
      f.close()

# print(stroki)

slov = {}
prices = {}
q = {}
for stroka in stroki:
    strStrip = stroka.strip()
    spisokStr = strStrip.split(";")
    try:
        if spisokStr[0] in slov:
            slov[spisokStr[0]] = slov[spisokStr[0]] + int(spisokStr[1])
        else:
            slov[spisokStr[0]] = int(spisokStr[1])

        if spisokStr[0] in prices:
            prices[spisokStr[0]] = (prices[spisokStr[0]] + float(spisokStr[2])) / 2

        else:
            prices[spisokStr[0]] = float(spisokStr[2])



    except:
        print("недопустимая строка в файле:", strStrip)
#print("-----------------------------------------")

print(slov)
print(prices)
itog = 0.0
    #if spisokStr[0] in q:
        #q[spisokStr[0]] = int(q[spisokStr[1]]) * int(q[spisokStr[2]])
for key, value in slov.items():
    itog += value * prices[key]
print("Наименование:", key, "количество:", value, "цена:", prices[key], "сумма:", value * prices[key])
print(itog)

zapis = zapis_v_faile.txt
with open(zapis, 'w') as file_object:
    file_object.write("Наименование:", key, "количество:", value, "цена:", prices[key], "сумма:", value * prices[key])
    file_object.write(itog)
    