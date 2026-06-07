mylist = [3, 8, 40, 10, 33, 82, -8, -12, -800, 2000, -5]
global chislo
#5 сумма всех положительных чисел
def PlusChislo():
    Otvet = 0
    for chislo in mylist:
        if chislo > 0:
            Otvet += chislo
    print("Сумма всех положительных чисел:", Otvet)
#6 сумма всех отрицательных чисел
def MinusChislo():
    Otvet = 0
    for chislo in mylist:
        if chislo < 0:
            Otvet += chislo
    print("\nСумма всех отрицательных чисел:", Otvet, "\n")
#7 вывести на экран все четные положительные числа
def ChetPlusChislo():
    for chislo in mylist:
        if chislo % 2 == 0 and chislo > 0:
            print(f"Все четные положительные числа: {chislo}")
#8 вывести на экран все нечетные положительные числа
def NeChetPlusChislo():
    print("")
    for chislo in mylist:
        if chislo % 2 != 0 and chislo > 0:
            print(f"Все нечетные положительные числа: {chislo}")
#9 вывести на экран все четные отрицательные числа
def ChetMinusChislo():
    print("")
    for chislo in mylist:
        if chislo % 2 == 0 and chislo < 0:
            print(f"Все четные отрицательные числа: {chislo}")
#10 вывести на экран все нечетные отрицательные числа
def NeChetMinusChislo():
    print("")
    for chislo in mylist:
        if chislo % 2 != 0 and chislo < 0:
            print(f"Все нечетные отрицательные числа: {chislo}")
PlusChislo()
MinusChislo()
ChetPlusChislo()
NeChetPlusChislo()
ChetMinusChislo()
NeChetMinusChislo()