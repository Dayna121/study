import random
rounds = 0
def round():
    while True:
        r = input("Введите количество раундов до 5:")
        try:
            f = int(r)
        except:
            print("Ошибка! Введите число а не буквы")
            continue
        if f > 5:
            print("Ошибка! Введите число до 5")
            continue
        return f

rounds = round()
def viborPolzovatel():
    #for i in range(rounds):
    while True:
        kw = input("Выберите: 1 камень; 2 ножницы; 3 бумага\n")
        try:
            a = int(kw)
            if a >= 1 and a <= 3:
                break
            else:
                print("Ошибка. Нужно выбрать число от 1 до 3! Повторите ввод ")
        except:
            print("Ошибка! Введите число от 1 до 3 а не буквы! Повторите ввод")
            #continue
            #return k
        #if a > 3:
            #print("Ошибка! Введите число до 3")
            #return k
            #continue
    return a
   #-------------------------------------------------
k = viborPolzovatel()
if k == 1:
    print("Вы выбрали камень")
elif k == 2:
    print("Вы выбрали ножницы")
elif k == 3:
    print("Вы выбрали бумага")

comp = random.randint(1, 3)
if comp == 1:
    print("Компьютер выбрал камень")
elif comp == 2:
    print("Компьютер выбрал ножницы")
elif comp == 3:
    print("Компьютер выбрал бумагу")

    #камень
if k == 1 and comp == 1:
    print("Ничья")
elif k == 1 and comp == 3:
    print("Проигрыш")
elif k == 1 and comp == 2:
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
viborPolzovatel()