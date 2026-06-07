try:
    f = open('d:\\new_tov.txt','r')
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
    spiokStrSplit = strStrip.split(";")
    sum = int(spiokStrSplit[1]) * int(spiokStrSplit[2])
    print("Наименовани:", spiokStrSplit[0], ", ценв:", spiokStrSplit[1], ", количество:", spiokStrSplit[2], ", сумма:", sum)
    itog += sum

print("-----------------------------------------")
print(itog)