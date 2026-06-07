list = [1, 2, 3, 4, 5]
list.append(6)
list.append(7)
list.append(33)
list.append(82)
list.append(-8)
list.append(-12)
list.append(800)
list.append(2000)
list.append(-5)
def myMax(someList):
    maxSL = max(someList)
    return maxSL
global maxSL
maxZ = myMax(list)
print('макс значение =', maxZ)
#print(list)

# max_list = max(list)
# min_list = min(list)
#print(max_list + min_list)
# otvet = max_list + min_list
# print(otvet)
myMax
#print("Максимальное значение:", max(list), "минимальное значение:", min(list), "сумма обоих:", max(list) + min(list))
