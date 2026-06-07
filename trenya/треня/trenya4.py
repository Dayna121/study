with open('C:\\Users\\Home\\Desktop\\alg\\vhodDann.txt','r') as f:
    allTxt = f.read()
razdelennyeStroki = allTxt.split('\n')
zagolovok = razdelennyeStroki[0].split(';')

slovar = {}

price = None
count = 0
proizvoditel = 0
index = 0

# spisok = [1, 2]
# for luboenazvanieperemennoi in spisok:
#     print(luboenazvanieperemennoi)

for s in zagolovok:
    if s == 'цена':
        price = index
    if s == 'количество':
        count = index
    if s == 'производитель':
        proizvoditel = index
    index += 1

cymma = 0
index = 0
while index < len(razdelennyeStroki) - 1:
    index += 1
    # print(razdelennyeStroki[index])
    razbitayaStroka = razdelennyeStroki[index].split(';')
    #print(razbitayaStroka)
    k = float(razbitayaStroka[price].replace(',', '.')) * int(razbitayaStroka[count])

    if razbitayaStroka[proizvoditel] in slovar:
        slovar[razbitayaStroka[proizvoditel]] += k
    else:
        slovar[razbitayaStroka[proizvoditel]] = k
    cymma += k
    #print("Общая сумма:", cymma)
    #print(slovar)
    # vvoduser это proizvoditel/ vendot its slovar/ sum its cymma
proizvoditel = "Creative", "Asus", "Hama", "AudioQuest", "Cambridge", "RME", "Korg", "C-Media", "NAD", "Huawei", "ZTE", "NETGEAR", "Pantech", "Alcatel", "TP-LINK", "ARK", "Beeline", "Tenda", "D-Link"

slovar[proizvoditel] = cymma
if proizvoditel in slovar:
    slovar[proizvoditel] += cymma
else:
    slovar[proizvoditel] = cymma
for slovo in slovar:
    print(slovo,":",cymma)