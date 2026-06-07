try:
    f = open('c:\\popp\\lipop.txt', 'r')
    stroki = f.readlines()
    print(stroki)
except:
    print("такого файла нет")
finally:
    f.close()

for s in stroki:
    print(s)