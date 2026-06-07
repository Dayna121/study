with open('C:\\Users\\User1\\Desktop\\alg\\vod.txt','r') as f:
    alltxt = f.read()
# print(alltxt.split())
splitStroki = alltxt.split("\n")
title = {}
proiz = {}
kat = {}
proizkat = {}
for s in splitStroki:
    title = s.split(";")    # print(title)
    break

indexPrice = None
indexCount = None
indexProiz = None
indexKat = None
index = 0

itog = 0
while index < len(title):
    kat1 = {}
    if title[index] == "цена":
        indexPrice = index
    if title[index] == "количество":
        indexCount = index
    if title[index] == "производитель":
        indexProiz = index
    if title[index] == "категория":
        indexKat = index
    index += 1

index = 1
while index < len(splitStroki)-1:
    everyStr = splitStroki[index]    # print(everyStr)
    spisokStr = everyStr.split(";")    # print(spisokStr)
    # price = float(index[2])
    price = float(spisokStr[indexPrice].replace(",", "."))    # print(price)
    count = int(spisokStr[indexCount])
    itogStr = (price*count)
    category = spisokStr[indexKat]
    vendor = spisokStr[indexProiz]


    if category in kat:
        tekDataCategory = kat[category]
        # print("tekDataCategory", tekDataCategory)
        if vendor in tekDataCategory:
            tekDataCategory[vendor] += itogStr
            kat[category] = tekDataCategory
        else:
            tekDataCategory[vendor] = itogStr
            kat[category] = tekDataCategory
    else:
        proiz = {}
        proiz[vendor] = itogStr
        kat[category] = proiz
        # print("kat", kat)
    itog += itogStr
    index += 1
# print(kat)
for s in proiz:
    print("Производитель: " + s + " сумма продажи =: " + str(proiz[s]))
for n in kat:
    print("Категория товара: " + n + " сумма продажи =: " + str(kat[n]))

print("Общий итог:", itog)


# что бы сделать разные производители нужно через цикл

# {
# 'звуковая карта': {
#     'Creative': 542410.0,
#     'Asus': 859665.3999999999,
#     'Hama': 3031.6,
#     'AudioQuest': 143220.0,
#     'NAD': 264000.0,
#     'Cambridge': 69223.0,
#     'Korg': 113300.0,
#     'RME': 623018.0,
#     'C-Media': 3905.0},
#  '3G / LTE модемы': {
#      'Huawei': 189887.5,
#      'Creative': 141218.0,
#      'Asus': 68369.4,
#      'ZTE': 80268.1,
#      'NETGEAR': 225338.30000000002,
#      'Pantech': 17017.0,
#      'Alcatel': 13706.0,
#      'TP-LINK': 114873.0,
#      'ARK': 9702.0,
#      'Beeline': 25641.0, 'Tenda': 20482.0, 'D-Link': 30346.800000000003}}
