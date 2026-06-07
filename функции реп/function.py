# def box():
#     for _ in range(5):
#         print('*' * 5)


# def box(height, width):
#     for _ in range(height):
#         print('*' * width)
# box(3,3)
# box(2,6)

# def draw_triangle(fill,base):
#     for i in range(base):
#         if base * 2:
#
#             print(f"{fill}")
#         else:
#             print("Введенное число не явл четным")
# draw_triangle(input('введите заполнитель'), int(input("Введите число")))

# def fio(surname,name,patronymic):
#     print(surname.upper(),name.upper(),patronymic.upper())
# fio(input(),input(), input())
#это глобал пер
# a = 10
# b = 'Привет'
#
# def func1():
#     global a #если вызвать f2 сначала то будет 10
#     x = 2025 #это локальная пер
#     a = 8 #это тоже лок пер
#     print(a)
#     print(b)
#     print(x)
# def func2():
#     print(a)
#     print(b)
#     #print(x) не работает
# func1()
# func2()

# # Функции с параметрами (аргументами)
# #это знач которые передаем внутрь функции
# def convert_to_celsius(t):#3 t локальная
#     print((5/9) * (t - 32))#4 в t
# temp = float(input('Температура по Фаренгейту:\t'))#глобал #1input
# convert_to_celsius(temp)#2 temp

#Задание 1
# def convert_to_miles(km):
#     miles = km * 0.6214
#     return miles
#
# x = convert_to_miles(float(input()))
# print(x)
#ДЗ
#Задание 1
# 1. Напишите функцию get_days(month), которая принимает в
# качестве аргумента номер месяца и возвращает количество дней
# в данном месяце. По-умолчанию год считается не високосным.
def get_days(month):
    slovar ={1: "31",2:"28",3:"31",4:"30",5:"31",6:"30",7:"31",8:"31",9:"30",10:"31",11:"30",12:"31"}
    #spis = [31,28,31,30,31,30,31,31,30,31,30,31]
    #
    for key in slovar.:

    #     if  == month:
    # if month == 1 or 3 or 5 or 7 or 8 or 10 or 12:
    #     print(f"количество дней в этом месяце: 31")
    # elif month == 4 or 6 or 9 or 11:
    #     print(f"количество дней в этом месяце: 30")
    # elif month == 2:
    #     print(f"количество дней в этом месяце: 28")


days = get_days(int(input("напишите номер месяца от 1 до 12: ")))
print(days)
#Задание 2+
# def length(word1,word2):
#     if len(word1) == len(word2):
#         return True
# l = length(str(input()),str(input()))
# print(l)