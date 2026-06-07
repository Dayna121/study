# Треугольный вложенный список
# Задача: создать список, в качестве элементов которого будет СЛУЧАЙНЫЕ ЧЁТНЫЕ ПОЛЖИТЕЛЬНЫЕ ДВУЗНАЧНЫЕ числа,
# в первом списке должен быть 1 элемент, во втором на 1 больше, и так далее до 20 элементов
# и вывеести его в консоль, должно получиться например
import random


# индекс элемента списка 0 = [22]
# индекс элемента списка 1 = [24, 44]
# индекс элемента списка 2 = [26, 68, 8]
# индекс элемента списка 3 = [28, 62, 8, 10]
# индекс элемента списка 4 = [30, 64, 8, 10, 40]
# индекс элемента списка 5 = [32, 66, 8, 10, 40, 50]
# индекс элемента списка 6 = [52, 68, 8, 10, 40, 50, 60]
# индекс элемента списка 7 = [72, 70, 8, 10, 40, 50, 60, 80]
# индекс элемента списка 8 = [82, 72, 8, 10, 40, 50, 60, 80, 20]
# индекс элемента списка 9 = [92, 74, 8, 10, 40, 50, 60, 80, 10, 20]

# и т. д.

def getRandomChetnoeChislo():
    while True:
        chislo = random.randint(10, 99)
        # print("chislo", chislo)
        if chislo % 2 == 0:
            return chislo

spisok = []

for i in range(21):
    #print(i)
    newSpis = []
    for ii in range(i):
        newSpis.append(getRandomChetnoeChislo())
    # print(f"индекс элемента списка", i, "=", newSpis)
    # print("len(newSpis)", len(newSpis))
    if i != 0:
        spisok.append(newSpis)
for i in range(21, 0, -1):
    #print(i)
    newSpis = []
    for ii in range(i):
        newSpis.append(getRandomChetnoeChislo())
    # print(f"индекс элемента списка", i, "=", newSpis)
    # print("len(newSpis)", len(newSpis))
    if i != 0:
        spisok.append(newSpis)
def aaa(newSpis):
    index = 0
    while index < len(newSpis):
        print(f"индекс элемента списка", index, "=", newSpis[index])
        index += 1

aaa(spisok)
