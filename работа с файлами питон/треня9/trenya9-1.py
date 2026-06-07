titles = []
dataSet = []
# прочитать файл входные данные1.csv или входные данные2.csv и создать список заголовков и список строк со вложенными словарями, вида:
# dataSet = [{"категория": "звуковая карта", "артикул" :  '356165', 'производитель' : 'Creative', 'тип' : 'геймерска¤', 'тип подключения' : 'внутренн¤¤', 'интерфейс' : 'PCIe'}, {"категория": "звуковая карта", "артикул" :  '356165', 'производитель' : 'Creative', 'тип' : 'геймерска¤', 'тип подключения' : 'внутренн¤¤', 'интерфейс' : 'PCIe'}]

spisStrok = None

with open('C:\\Users\\Home\\Desktop\\vd\\входные данные1.csv', "r") as f:
    spisStrok = f.read().split("\n")
# print('type(spisLines)', type(spisStrok))
# print(spisStrok)

firstStroka = True

for stroka in spisStrok:
    # print(stroka)
    strokaSplit = stroka.split(";")
    # print(strokaSplit)

    if firstStroka:
        titles = strokaSplit
        firstStroka = False
    else:
        # print(strokaSplit)
        newStrokaDict = {}
        index = 0;
        for s in strokaSplit:
            # print(s)
            newStrokaDict[titles[index]] = s
            index += 1
            # print(newStrokaDict)
        dataSet.append(newStrokaDict)

#print(titles)
print(dataSet)
def priceDataset():
    for dat in dataSet:
        # print(type(dat))
        d = dat.get('цена')
        #d = str(d)
        #d = dat['цена']

        if d == None:

            d2 = d.replace(',', '.')
            d2 = float(d2)
            d2 = float(d2)
            if isinstance(d2, float):
                print(d2)


# for chislo in dataSet:
#     kolvo = chislo.get('количество')
#     kolvo = int(kolvo)
#     if isinstance(kolvo, int):
#         print(kolvo)

#kolDataset()
priceDataset()

# вывести на экран сумму по строке (цена * количество) и в конце общую сумму
# Производитель = такой-то, категория = такая-то, цена = 50, количество = 100, сумма (рассчитать) = 5000
# ---------------------------
# Общая сумма = 654654564654









