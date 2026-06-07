import random
print("Введите количество раундов до 5:")
rounds = int(input())
knb = ("Выберите: 1 камень; 2 ножницы; 3 бумага")
print(knb)
k = int(input())
if rounds >= 5:
    if k == 1:
        print("Вы выбрали камень")

    elif k == 2:
        print("Вы выбрали ножницы")

    elif k == 3:
        print("Вы выбрали бумага")

    comp = random.randint(1,3)

    if comp == 1:
        print("Компьютер выбрал камень")

    elif comp == 2:
        print("Компьютер выбрал ножницы")

    elif comp == 3:
        print("Компьютер выбрал бумагу")

    #-------------------------------------------------

    #камень
    if k == 1 and comp == 1:
        print("Ничья")
    if k == 1 and comp == 3:
        print("Проигрыш")
    if k == 1 and comp == 2:
        print("Выигрыш")
    #ножницы
    if k == 2 and comp == 2:
        print("Ничья")
    if k == 2 and comp == 1:
        print("Проигрыш")
    if k == 2 and comp == 3:
        print("Выигрыш")
    #бумага
    if k == 3 and comp == 3:
        print("Ничья")
    if k == 3 and comp == 2:
        print("Проигрыш")
    if k == 3 and comp == 1:
        print("Выигрыш")
else:
    print("недопустимое значение")