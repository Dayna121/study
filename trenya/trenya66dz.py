slov1 = {'vendor':{'apple':100, 'sony':200}}

slov1["employers"] = {'microsoft':1500} # первый вариант добавления
slov1["employers"]["nvidia"] = 2000 # второй вариант добавления
slov1["employers"]["toyota"] = 3000
slov1["employers"]["suzuki"] = 4000
slov1["employers"]["honda"] = 5000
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
def VendorSlov():
    vendor = slov1['vendor']
    print('vendor')
    print('-----')
    print('v', vendor)
    for company1 in vendor:
        if company1 == 'apple':
            print("Компания apple, оборот ", vendor['apple'], "млрд. денег")
        else:
            print("Компания sony, оборот ", vendor['sony'], "млрд. денег")
#print(vendor)
def EmployersSlov():
    employers = slov1['employers']
    print('\nemployers')
    print('-----')
    #print(employers)
    for company2 in employers:
        if company2 == 'microsoft':
            print("В фирме microsoft", "работает", employers['microsoft'], "человек")
        elif company2 == 'nvidia':
            print("В фирме nvidia", "работает", employers['nvidia'], "человек")
        elif company2 == 'toyota':
            print("В фирме toyota", "работает", employers['toyota'], "человек")
        elif company2 == 'suzuki':
            print("В фирме suzuki", "работает", employers['suzuki'], "человек")
VendorSlov()
EmployersSlov()

print('vendor', vendor)
print('employers', employers)