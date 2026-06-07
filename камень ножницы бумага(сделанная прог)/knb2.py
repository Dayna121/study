import random

#выбор игрока
def vybor():
    while True:
        per = input("\nВыберите : (1 камень, 2 ножницы, 3 бумага) ")
        if per == "3" or per == "2" or per == "1":
            break
        else:
            print("!недопустимое значение!")
    return int(per)

#ввод попыток и проверка допустимого ввода числа попытки
def kpopit():
    while True:
        popitka = input("|Введите : кол-во попыток (до 10)| ")
        try:
            p = int(popitka)
        except:
            print("!недопустимое значение!")
            continue

        if p <= 10:
            return p
        else:
            print("!нужно число меньше 10!")

list = ['1 камень', '2 ножницы', '3 бумага']
# print(list)


points = 0
compic = 0

popitka = kpopit()

#смена пользователя
for k in range(popitka):
    #выбор пользователя
    knb = vybor()
    print("[Выбор игрока] :", list[knb - 1])
    #выбор компа1
    comp = random.randint(1, 3)
    print("[Выбор компьютера] :", list[comp-1])

#проверка:
    #камень
    if knb == 1 and comp == 1:
        print("\n_Ничья_")
        points += 1
        compic += 1
        print("\nОчки игрока:", points)
        print("Очки компа:", compic)

    if knb == 1 and comp == 2:
        points += 1
        print("\n_Выигрыш игрока_")

        print("\nОчки игрока:", points)
        print("Очки компа:", compic)

    if knb == 1 and comp == 3:
        print("\n_Проигрыш игрока_")
        compic += 1
        print("\nОчки компа:", compic)
        print("\nОчки игрока:", points)

    #ножницы
    if knb == 2 and comp == 2:
        print("\n_Ничья_")
        points += 1
        compic += 1
        print("\nОчки игрока:", points)
        print("Очки компа:", compic)

    if knb == 2 and comp == 3:
        points += 1
        print("\n_Выигрыш игрока_")
        print("\nОчки игрока:", points)
        print("Очки компа:", compic)

    if knb == 2 and comp == 1:
        print("\n_Проигрыш игрока_")
        compic += 1
        print("\nОчки компа:", compic)
        print("\nОчки игрока:", points)

    #бумага
    if knb == 3 and comp == 3:
        print("\n_Ничья_")
        points += 1
        compic += 1
        print("\nОчки игрока:", points)
        print("Очки компа:", compic)

    if knb == 3 and comp == 1:
        print("\n_Выигрыш игрока_")
        points += 1

    if knb == 3 and comp == 2:
        print("\n_Проигрыш игрока_")
        compic += 1
        print("Очки компа:", compic)
        print("\nОчки игрока:", points)



#вывод кол-во очков
print("\nПО ИТОГУ:")
print("\nВАШИ ОЧКИ:",  points)
print("\nОЧКИ КОМПЬЮТЕРА:", compic)

#вывод итога игры
if points == compic:
    print("\n#НИЧЬЯ#")
if points > compic:
    print("\n#ПОБЕЖДАЕТ ИГРОК#")
if points < compic:
    print("\n#ПРОИГРЫВАЕТ ИГРОК#")
