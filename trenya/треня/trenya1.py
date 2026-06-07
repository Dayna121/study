with open('C:\\Users\\\Home\\Desktop\\alg\\vhodDann.txt','r') as f:
    allTxt = f.read()
#print(allTxt)

razdelennyeStroki = allTxt.split('\n')
#print(razdelennyeStroki)
#print(razdelennyeStroki[0])

zagolovok = razdelennyeStroki[0].split(';')
#print(zagolovok)
price = None
count = 0

index = 0;
for zag in zagolovok:
    if zag == 'цена':
        price = index
    if zag == 'количество':
        count = index
    index += 1

#print('price', price)
#print('count', count)
cymma = 0
index = 0
while index < len(razdelennyeStroki) - 1:
    index += 1
    # print(razdelennyeStroki[index])
    razbitayaStroka = razdelennyeStroki[index].split(';')
    #print(razbitayaStroka)
    k = float(razbitayaStroka[price].replace(',', '.')) * int(razbitayaStroka[count])
    cymma += k
print(cymma)

# for stroka in txt:
#     print(stroka)