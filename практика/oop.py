# class Person:  # классы
#     name = 'Алан'
#     age = 125
#     specialty = 'мечник'
#
#     def say(self):  # методы
#         print('Привет')
#
#
# person1 = Person()
# print(person1.name)
# person1.say()
#
# person2 = Person()  # второй перс на основе первого класса
# person2.name = 'Берсерк'  # имя персу
# print(person2.name)

# более продвинутый способ создания класса

# class Person:
#     '''
# Документация к персонажу:
# gdggd
# name - имя
# age - возраст
# speciality - специализация
#     '''
#     def __init__(self, name, age, speciality):
#         self.name = name #имя селф чаще всего совпадает с именем переменной(аргумент)
#         self.age = age
#         self.speciality = speciality
#         #print('объект создан')
#     def say(self):
#         print(f'Привет! Меня зовут {self.name}')
#     def __str__(self):
#         return f'Это класс персонажа'
#
#
# person1 = Person('Алан', 100, 'мечник')
# print(person1.name)
# print(person1.age)
# print(person1.speciality)
# person1.say()
#
# person2 = Person('Берсерк',150,'лучник')
# print(person2.name)
# print(person2.age)
# print(person2.speciality)
# person2.say()
#
# person3 = Person('Троль', 489, 'НЕТ')
# print(person3)
# print(person3.__doc__)


# class Gamer:
#     '''
#     name - имя персонажа
#     age - возраст
#     element - магический элемент
#     '''
#     def __init__(self,name,age,element):
#         self.name = name
#         self.age = age
#         self.element = element
#
#     def say(self):
#         print(f'Мой элемент {self.element} сильнее твоего элемента')
#     def deisvie(self, food):
#         print(f'это мой {food} не видишь я его ем? *cъел {food}*')
#
# goblin = Gamer('Гидра', '190', 'земля')
# print(goblin.name, goblin.age, goblin.element)
# goblin.say()
# goblin.deisvie('мухомор')
#
# print(goblin.__doc__)


# НАСЛЕДОВАНИЕ КЛАССОВ

# class Transport: #родительский класс
#     def __init__(self, speed,color,brand):
#         self.speed = speed
#         self.color = color
#         self.brand = brand
#
#     def sound(self):
#         print('Бип')
#
#
# class Car(Transport): #дочерний класс
#     def __init__(self, speed,color,brand, owner):
#         super().__init__(speed,color,brand)
#         self.owner = owner
#     def car_owner(self):
#         print(f'Владелец {self.owner}')
#
# car1 = Car(100,'красный','BMW','Иван')
# print(car1.speed)
# print(car1.color)
# print(car1.brand)
# print(car1.owner)
# car1.sound()
# car1.car_owner()


# class Character: #Родительский
#     def __init__(self, fav_food, lang, hobby):
#         self.fav_food = fav_food
#         self.lang = lang
#         self.hobby = hobby
#
#     def say(self):
#         print('HI')
#
#
# class Person(Character): #дочерний класс
#     def __init__(self,fav_food, lang, hobby,name,age,contry):
#         super().__init__(fav_food, lang, hobby)
#         self.name = name
#         self.age = age
#         self.contry = contry
#
#
# person1 = Person('спагетти', 'русский', 'шитье', 'Ева','15', 'Россия')
# print(person1.fav_food)
# print(person1.lang)
# print(person1.hobby)
# print(person1.name)
# print(person1.age)
# print(person1.contry)
# person1.say()

# декораторы

# Встроенные декораторы

# @register - позволяет выполнять код, после выполнения всех команд
# from atexit import register

# @register #декоратор / выполняется всегда в конце/ оборачивает функцию над которой она написана
# def func():
#     print('Конец выполнения программы')
#
# text = input('Введите данные:\t')
#
# for i in range(5):
#     print(text)

# # @singledispatch - выполняет разные команды в зависимости от типа данных
# from functools import singledispatch
#
# @singledispatch
# def base_func(arg):
#     print('Введите целое число, список или строку')
#
# @base_func.register(int) #декоратор для обработки целых чисел
# def _(arg): #не важно какое имя поэт _
#     print(arg + 10)
#
# @base_func.register(list) #декоратор для обработки списка
# def _(arg):
#     print(arg * 2)
#
#
# @base_func.register(str)
# def _(arg):
#     for i in arg:
#         print(i)
#
# base_func('Привет')
# base_func(2026)
# base_func([1, 2, 3, 4, 5])
# base_func(3.14)


# @dataclass - упрощает иницилизацию (создание) параметров объекта

# from dataclasses import dataclass
#
# @dataclass
# class Person:
#     name: str
#     age : int
#     spec: str
#
#     def say(self):
#         print(f"Меня зовут {self.name}")
#
# person1 = Person('Кузя', 129, 'домовой')
#
# print(person1.name)
# print(person1.age)
# print(person1.spec)
# person1.say()

# создание собственного декоратора
# def my_decorator(func):
#     print('Мой декоратор')
#     def wrapper():
#         print(f'-- до функции {func.__name__}')
#         func()
#         print(f'-- после функции {func.__name__}')
#     return wrapper
#
# @my_decorator
# def main():
#     print('Обернутая функция')
#
# print('СТАРТ -->')
# main()
# print('<-- СТОП')


# класс декортаор создание
# class MyDecorator:
#     def __init__(self, func):
#         print(f'Класс {__class__.__name__}')
#         self.func = func
#     def __call__(self):
#         print('-- Перед вызовом функции')
#         self.func()
#         print('-- После вызова функции')
#
# @MyDecorator
# def main():
#     print('Моя функция')
#
# print('НАЧАЛО')
# main()
# print('КОНЕЦ')


# class MyDecorator:
#     def __init__(self, func):
#         print(f'Класс {__class__.__name__}')
#         self.func = func
#
#     def __call__(self, *args):
#         print('-- Перед вызовом функции')
#
#         if args[0] % 2 == 0:
#             print('четное')
#         else:
#             print('нечетное')
#         print(self.func(*args))
#         print('-- После вызова функции')
#
#
# @MyDecorator
# def main(x):
#     return x ** 2
#
# print('НАЧАЛО')
# main(8)
# print('КОНЕЦ')


# получ строчку и возвращает длину строки

# class MyDecorator:
#     def __init__(self, func):
#         print(f'Класс {__class__.__name__}')
#         self.func = func
#
#     def __call__(self, *args):
#         #input('Введите слово:')
#
#         print(self.func(*args))
#         print('-- После вызова функции')
#
#
# @MyDecorator
# def main(x):
#     words = x.split()
#     for word in words:
#         return len(word)
#
# print('НАЧАЛО')
# main('eheh, ewkwelk,in22rn')
# print('КОНЕЦ')
