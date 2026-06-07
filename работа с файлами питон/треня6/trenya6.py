slov1 = {'vendor':{'apple':100, 'sony':200}}
slov1["employers"] = {'microsoft':1500} # первый вариант добавления
slov1["employers"]["nvidia"] = 2000 # второй вариант добавления
slov1["employers"]["toyota"] = 3000
slov1["employers"]["suzuki"] = 4000

vendor = {}
employers = {}

# Задача: переложить все данные из словаря slov1 в соответствующие словари: vendor, employers и вывести данные заполненных словарей в консоль, вида:
# vendor
# ------
# Компания apple, оборот 100 млрд. денег
# Компания sony, оборот 200 млрд. денег
#
# employers
# --------
# В фирме microsoft работает 1500 человек
# В фирме nvidia работает 2000 человек

def printAllSlov(mySlov):
    for level1Key in mySlov:
        print("ключ", level1Key, "значение", mySlov[level1Key])
        for level2Key in mySlov[level1Key]:
            # print(level2Key)
            print("ключ", level2Key, "значение", mySlov[level1Key][level2Key])

# printAllSlov(slov1)

def makeNeedsSlov(mySlov, slovName):
    newSlov = {}
    for slovKey in mySlov:
        if slovKey == slovName:
            for key in mySlov[slovKey]:
                # print("key", key)
                newSlov[key] = mySlov[slovKey][key]
    return newSlov

def makeNeedsSlov1(mySlov, slovName):
    if slovName in mySlov:
        return mySlov[slovName]
    else:
        return {}

vendor = makeNeedsSlov(slov1, "vendor")
print("vendor", "\n--------")
for v in vendor:
    print("Компания", v, ",оборот" ,vendor[v], "млрд. денег")

employers = makeNeedsSlov1(slov1, "employers")
print("\nemployers", "\n--------")
for e in employers:
    print("В фирме", e, "работает" ,employers[e], "человек")