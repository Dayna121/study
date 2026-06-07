# конструкция with+
#прог считала сколько кажд слоов встреч в файле+
#общ кол слов+
# статистика по всем словам( сколько свтречаются в файле)
#
#try:
    #f = open('C:\\wi\\text2.txt','r')
    # что-то делаем с файлои: читаем/записываем и т. д.
    #stroki = f.readlines()
#except:
    #print("такого файла нет - запишем эту ошибку в log")
#finally:
      #f.close()
with open('C:\\Users\\User1\\Desktop\\wi\\wordsStatistics2.txt','r') as file:
    stroki = file.read()

stroki = stroki.replace(".", "")
stroki = stroki.replace(";", "")
stroki = stroki.replace("—", "")
stroki = stroki.replace(",", "")
stroki = stroki.replace("-", "")
spis = []
slova = stroki.split()
kolichestvo = len(slova)
print("Количество слов:", kolichestvo)
#user = input("введите строку для поиска:")
#print(f"Строка {user} встречается {slova.count(user)} раз")

index = 0
for a in slova:
    slova[index] = a.lower()
    index += 1

for a in slova:
    if a not in spis:
        spis.append(a)

for a in spis:
    print(a, slova.count(a))

print("Статистика всех слов:", len(spis))
