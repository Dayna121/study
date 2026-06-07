import os
#если нет перевода в словаре то в файл записываем - net ptrevoda и вывод в консоль что у опр слова отсутств переввод
with open('C:\\Users\\User1\\Desktop\\pi\\original1.txt','r') as file:
    stroki = file.read()
slovar = {"william" : "Уильям", "henry" :"Генри", "gates" : "Гейтс", "iii" : "3", "born" :"Родился", "october" : "Октября", "is" : "Является", "american" : "Американский", "businessman": "Бизнесмен", "investor": "Инвестор", "philanthropist" : "Благотворитель", "and" : "и", "writer" : "Писатель", "best" : "Лучший", "know" : "Известный", "for" : "Для", "co-founding" : "соучредитель", "software" : "программное обеспечение", "giant" : "гигантский"}
stroki = stroki.replace("(", "")
stroki = stroki.replace(")", "")

spisunikalslov = []
slova = stroki.split()


kolichestvo = ("Количество слов:", len(slova))
#print("Количество слов:", kolichestvo)
index = 0
for a in slova:
    slova[index] = a.lower()
    index += 1

for a in slova:
    if a not in spisunikalslov:
        spisunikalslov.append(a)

#for a in spis:
    #print(a, slova.count(a))
statistics = ("Статистика всех слов: ",len(spisunikalslov))
with open('C:\\Users\\User1\\Desktop\\pi\\perevod1.txt', 'w') as f:
    for slovo in spisunikalslov:
        perevod = slovar.get(slovo)
        s = ""
        if perevod == None:
            s = slovo + " - " + "у этого слова отсутствует перевод"
            print(s)
        else:
            s = slovo + " - " + perevod

        f.write(s + "\n")

    f.write(str(kolichestvo) + "\n")
    f.write(str(statistics))