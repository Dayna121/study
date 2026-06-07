slov1 = {'vendor':{'apple':100, 'sony':200}}

slov1["employers"] = {'microsoft':1500} # первый вариант добавления
slov1["employers"]["nvidia"] = 2000 # второй вариант добавления
slov1["employers"]["toyota"] = 3000
slov1["employers"]["suzuki"] = 4000
#print(slov1)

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

# def VendorSlov():
#     vendor = slov1['vendor']
#     print('vendor')
#     print('-----')
#     print(vendor)
#     for key in vendor:
#         print("Компания", key, ", оборот ", vendor[key], "млрд. денег")
# def Vendor(slov1):
#     VendorSlov()
#     for slov1['vendor'] in slov1:
#         vendor['vendor'] = slov1['vendor']
#     return vendor
#
#
# def EmployersSlov():
#     employers = slov1['employers']
#     print('\nemployers')
#     print('-----')
#     for key in employers:
#         print("В фирме", key, ", работает ", employers[key], "человек")
def printallSlov(slov):
    for key1 in slov:
        if key1['vendor'] == slov['vendor']:

            for key2 in slov[key1]:
                print("Компания", key2, ", оборот ", slov[key1][key2], "млрд. денег")
        elif key1['employers'] == slov['employers']:
            for key2 in slov[key1]:
                 print("В фирме", key2, ", работает ", slov[key1][key2], "человек")
printallSlov(slov1)
