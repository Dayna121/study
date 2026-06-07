titles = []
dataSet = []
slovar = {}
# прочитать файл входные данные1.csv или входные данные2.csv и создать список заголовков и список строк со вложенными словарями, вида:
# dataSet = [{"категория": "звуковая карта", "артикул" :  '356165', 'производитель' : 'Creative', 'тип' : 'геймерска¤', 'тип подключения' : 'внутренн¤¤', 'интерфейс' : 'PCIe'}, {"категория": "звуковая карта", "артикул" :  '356165', 'производитель' : 'Creative', 'тип' : 'геймерска¤', 'тип подключения' : 'внутренн¤¤', 'интерфейс' : 'PCIe'}]

spisStrok = None

with open('C:\\Users\\User1\\Desktop\\vd\\входные данные1.csv','r') as f:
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
        #print(strokaSplit)
        for t in titles:
            for s in strokaSplit:
                print(s)
                slovar[t] = s
print(slovar)
#print(titles)



























# firstStroka = True
# for stroka in spisStrok:
#     splitStroka = stroka.split(";")
#     if firstStroka:
#         # print(stroka)
#         titles = splitStroka
#         firstStroka = False
#     else:
#         newStrokaDict = {}
#         index = 0
#         for s in splitStroka:
#             newStrokaDict[titles[index]] = s
#             index += 1
#         dataSet.append(newStrokaDict)
#
# # print(titles)
# print(dataSet)