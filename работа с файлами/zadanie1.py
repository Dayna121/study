try:
    f = open('C:\\Users\\User1\\Desktop\\wi\\new_tov.txt','r')
    # что-то делаем с файлои: читаем/записываем и т. д.
    stroki = f.readlines()

except:
    print("такого файла нет - запишем эту ошибку в log")
finally:
      f.close()

# print(stroki)

itog = 0

for stroka in stroki:
    strStrip = stroka.strip();
    spisokStrSplit = strStrip.split(";")
    try:
        sum = int(spisokStrSplit[1]) * int(spisokStrSplit[2])
        print("Наименовани:", spisokStrSplit[0], ", цена:", spisokStrSplit[1], ", количество:", spisokStrSplit[2], ", сумма:", sum)
        itog += sum
    except:
        print("недопустимая строка в файле:", strStrip)
print("-----------------------------------------")
print(itog)