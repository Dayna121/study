# Создайте функцию digit_sum(), которая принимает одно
# целое число num и выводит на экран монитора сумму его
# цифр.

# def digit_sum(num):
#    spis= []
#    spis.append(num)
#    # for s in spis:
#    print(sum(spis))
#
# digit_sum(int(input()))
def digit_sum(num):
    x=0
    for i in num:
        x+=int(i)
        print(x)
digit_sum(input())