with open('C:\\Users\\User1\\Desktop\\alg\\vhodDann.txt','r') as f:
    allTxt = f.read()
# print(allTxt)

razdelennyeStroki = allTxt.split('\n')

# print(razdelennyeStroki)

zagolovok = razdelennyeStroki[0].split(';')

price = None
count = 0

index = 0;
for zag in zagolovok:
    if zag == 'цена':
        price = index
    if zag == 'количество':
        count = index

    index += 1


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

