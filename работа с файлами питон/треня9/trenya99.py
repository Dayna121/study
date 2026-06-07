with open('C:\\Users\\User1\\Desktop\\vd\\входные данные1.csv','r') as f:
    read_file = f.read()
#print(read_file)
slovar = {}
titles = []
dataSet = []
# прочитать файл входные данные1.csv или входные данные2.csv и создать список заголовков и список строк со вложенными словарями, вида:
# dataSet = [{"категория": "звуковая карта", "артикул" :  '356165', 'производитель' : 'Creative', 'тип' : 'геймерска¤', 'тип подключения' : 'внутренн¤¤', 'интерфейс' : 'PCIe'}, {"категория": "звуковая карта", "артикул" :  '356165', 'производитель' : 'Creative', 'тип' : 'геймерска¤', 'тип подключения' : 'внутренн¤¤', 'интерфейс' : 'PCIe'}]
splitStroki = read_file.split("\n")
for titles in splitStroki:
    titles1 = titles.split(";")
    break
#print(titles1)
for splitStroki in slovar:
    if isinstance(titles1, list):
        slovar[titles1] = splitStroki
        print(slovar)

#сделать словарь где будет категория... а потом поместить все в список и передать датасет














