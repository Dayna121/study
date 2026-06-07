#нужно сделать спикок  и что бы чел запросил сколько раз это число встречается в программе
chislovoispis = [1,1,2,3,4,5,6,6,7,8,7,4,9, 11]

print("введите число до 9 и узнайте сколько раз оно встречается в программе:")

chislo = int(input())
for i in chislovoispis:
    if chislo > len(chislovoispis):
        break

chislo1 = chislovoispis.count(chislo)
print(chislo1)
