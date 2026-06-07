# конструкция with+
#прог считала сколько кажд слоов встреч в файле+
#общ кол слов+
# статистика по всем словам( сколько свтречаются в файле)
#try:
    #f = open('C:\\wi\\text2.txt','r')
    # что-то делаем с файлои: читаем/записываем и т. д.
    #stroki = f.readlines()
#except:
    #print("такого файла нет - запишем эту ошибку в log")
#finally:
      #f.close()
with open('C:\\Users\\User1\\Desktop\\wi\\text2.txt','r') as file:
    stroki = file.readlines()

slova = stroki[0].split()
kolichestvo = len(slova)
print(slova)
print("Количество слов:", kolichestvo)
user = input("введите строку для поиска:")
print(f"Строка {user} встречается {slova.count(user)} раз")

