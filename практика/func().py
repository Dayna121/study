#Локальные функции
#Локальные функции можно использовать только внутри той
# функции, в которой они определены. Например:
# def print_messages():
#     #определение локальных функций
#     def say_hello(): print("Hello")
#     def say_goodbye(): print("goodbye")
#     # вызов локальных функций
#     say_hello()
#     say_goodbye()
#
# #Вызов функции print_messages
# print_messages()
#Здесь функции say_hello() и say_goodbye() определены
# внутри функции print_messages() и поэтому по отношению к ней
# являются локальными. Соответственно они могут использоваться только внутри функции print_messages()

#Организация программы и функция main

#В программе может быть определено множество функций. И чтобы всех их упорядочить,
# одним из способов их организации является добавление
# специальной функции (обычно называется main),
# в которой потом уже вызываются другие функции:
# def main():
#     say_hello()
#     say_goodbye()
# def say_hello():
#     print("Hello")
# def say_goodbye():
#     print("Goodbye")
# #Вызов функции main
# main()

#Параметры функции
#Через параметры в функцию можно передавать данные.
# def say_hello(name):
#     print(f"Hello, {name}")
#
# say_hello("Tom")
# say_hello('Bob')
# say_hello("Alice")

#При вызове функции значения передаются параметрам по позиции
# def print_person(name,age):
#     print(f"Name: {name}")
#     print(f"Age: {age}")
#
#
# print_person("Tom", 37)

#Значения по умолчанию
# def say_hello(name='Tom'):
#     print(f"Hello, {name}")
#
# say_hello() # здесь параметр name будет иметь значение "Tom"
# say_hello("Bob")

#Если функция имеет несколько параметров, то необязательные параметры должны идти после обязательных. Например:
#Здесь параметр age является необязательным и по умолчанию имеет значение 18.
# Перед ним расположен обязательный параметр name.
# def print_person(name, age = 18):
#     print(f"Name: {name} Age: {age}")
#
#
# print_person("Bob")
# print_person("Tom", 37)

#Передача значений параметрам по имени. Именованные параметры
# def print_person(name,age):
#     print(f"Name: {name} Age: {age}")
#
#
# print_person(age = 22, name= "Tom")

#Символ * позволяет установить, какие параметры будут именнованными - то есть такие параметры,
# которым можно передать значения только по имени.
# Все параметры, которые располагаются справа от символа *,
# получают значения только по имени:
# def print_person(name, *, age, company):
#     print(f"Name: {name} Age: {age} Company: {company}")
#
#
# print_person("Bob", age = 41, company ="Microsoft")
#Можно сделать все параметры именнованными, поставив перед списком параметров символ *:
# def print_person(*,  name, age, company):
#     print(f"Name: {name}  Age: {age}  Company: {company}")
#
#
# print_person(name="Bob", age = 41, company ="Microsoft")

# Если наоборот надо определить параметры, которым можно передавать значения только по позиции,
# то есть позиционные параметры, то можно использовать символ /:
# все параметры, которые идут до символа /
# , являются позиционными и могут получать значения только по позиции

# def print_person(name,age,company='Microsoft'):
#     print(f"Name: {name} Age: {age} Company: {company}")
#
#
# print_person("Tom", company="JetBrains", age = 24)
#...

#Неопределенное количество параметров
# С помощью символа звездочки можно определить параметр,
# через который можно передавать неопределенное количество значений.
# Это может быть полезно, когда мы хотим,
# чтобы функция получала несколько значений,
# но мы точно не знаем, сколько именно.
# def sum(*numbers):
#     result = 0
#     for n in numbers:
#         result += n
#     print(f"sum = {result}")
#
# sum(1, 2, 3, 4, 5)
# sum(3, 4, 5, 6)

#Возвращение результата
#оператор return
# def get_message():
#     return "Hello"
#
# message= get_message() # получаем результат функции get_message в переменную message
# print(message)
#
# # можно напрямую передать результат функции get_message
# print(get_message())

#Функция как тип
# В Python функция фактически представляет отдельный тип.
# Так мы можем присвоить переменной какую-нибудь функцию
# def say_hello(): print('hello')
# def say_goodbye(): print('goodbye')
#
# #message = say_hello()
# message = say_hello
# message()
# message = say_goodbye
# message()


#1
# def greet(name):
#     return f"Hello, {name}!"
#
# d = greet('ff')
# print(d)

#2
# def info(name, age):
#     print(name, age)
#
# #info("Alice", 30)# позиционные
# info(age=30, name="Alice") # ключевые

#3
# def add_item(item, lst=[]):  # плохо: один список на все вызовы
#     lst.append(item)
#     return lst

# лучше:
# def add_item(item, lst=None):
#     if lst is None:
#         lst = []
#     lst.append(item)
#     return lst
# a = add_item('d')
# print(a)
#4
# def print_all(*args, **kwargs):
#     print(args, kwargs)
#
# print_all(1, 2, 3, name="John", age=25)

#5 возврат значений
#Функция может возвращать одно значение или несколько (в виде кортежа). Это удобно для множественного результата
# def min_max(lst):
#     return min(lst), max(lst)
#
# min_val, max_val = min_max([1, 5, 3])
# print(min_val, max_val )

#6 Анонимные функции (lambda)
# lambda — это короткая функция без имени,
# состоящая из одного выражения.
# Часто используется с map, filter, sorted.

# square = lambda x: x ** 2
# print(square(5))  # 25
#lambda [параметры] : инструкция
# message = lambda: print("hello")
#
# message()  # hello
# mes = lambda num: num + 2
# print(mes(23))
# Если лямбда-выражение возвращает какой-то результат,
# то он указывается после двоеточия.

#7 Аннотации типов (type hints)

# def repeat(text: str, times: int = 2) -> str:
#     return text * times
# r = repeat('hello')
# print(r)

# def add(a: int, b: int) -> int:
#     return a + b
# print(add(5, 3))

# Чтобы указать тип переменной в Python,
# просто добавьте двоеточие с пробелом,
# за которым следует тип (str, int, List[] и т. д.),
# сразу после имени переменной.

# from typing import List
#
# name: str = 'Tommy'
# age: int = 24
# height_in_meters: float = 1.7
# colleagues: List[str] = ['Alicia', 'John']
# Аннотации типов в Python — это специальный синтаксис,
# который позволяет явно указывать ожидаемые типы данных
# для переменных, аргументов функций и возвращаемых значений.
# Это помогает разработчикам и IDE (среде разработки) точно понимать,
# какие типы данных ожидаются в разных частях программы,
# что ускоряет написание и отладку кода.

#8 Документирование (docstring)
# def add(a, b):
#     """Return the sum of a and b."""
#     return a + b

#9 Функции как объекты первого класса
# def apply(func, value):
#     return func(value)
#
# result = apply(lambda x: x * 2, 10)  # 20
# print(result)

#10 Декораторы
# Декоратор — это функция,
# которая принимает другую функцию
# и расширяет её поведение без изменения
# исходного кода. Junior должен уметь писать
# простые декораторы и понимать,
# как они работают.

# def timer(func):
#     global time
#     import time
#     def wrapper(*args, **kwargs):
#         start = time.time()
#         result = func(*args, **kwargs)
#         print(f"{func.__name__} took {time.time()-start:.4f}s")
#         return result
#     return wrapper
#
# @timer
# def slow_function():
#     time.sleep(1)
#
# slow_function()

#11  Рекурсия
# Рекурсивные функции вызывают сами себя.
# Нужно понимать механизм, но помнить об ограничении
# глубины рекурсии (по умолчанию ~1000) и возможности
# замены рекурсии итерацией.

# def factorial(n):
#     return 1 if n <= 1 else n * factorial(n - 1)
#
# print(factorial(3))

# 12 Встроенные функции для работы с коллекциями
# map(func, iterable) — применяет функцию к каждому элементу.
#
# filter(func, iterable) — оставляет элементы, для которых функция вернула True.
#
# zip(*iterables) — объединяет элементы из нескольких последовательностей.
#
# enumerate(iterable) — возвращает пары (индекс, элемент)

# 13 PEP 8 и стиль
# Имена функций — snake_case.
#
# Максимум 4 аргумента; если больше — используйте *args или передавайте объект.
#
# Функции должны делать что-то одно (Single Responsibility Principle).
#
# Избегайте побочных эффектов, если это не очевидно.

#14 Распаковка аргументов
# Операторы * и ** можно использовать не только при определении функции,
# но и при вызове, чтобы распаковать коллекции.
# def add(a, b, c):
#     return a + b + c
#
# nums = [1, 2, 3]
# print(add(*nums))          # 6
#
# config = {'a': 10, 'b': 20, 'c': 30}
# print(add(**config))       # 60

#15 Замыкания (closures)
# Функция может запоминать переменные из окружающей области
# видимости даже после того, как внешняя функция завершила выполнение.
# Это используется в декораторах и фабриках функций.

# def make_multiplier(n):
#     def multiplier(x):
#         return x * n
#     return multiplier
#
# times3 = make_multiplier(3)
# print(times3(10))  # 30

#15 Тестирование функций


#16 исключения

#17
# Функции-генераторы (yield).
#
# functools.partial для частичного применения.
#
# @staticmethod, @classmethod (если переходите к ООП).


















