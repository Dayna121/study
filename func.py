#оперделение функции:
def greet_user():
    print('Hello')
greet_user()

#Передача информации функции
def greet_user(username):
    print(f"Hello, {username.title()}!")
greet_user('jesse')
#Аргументы и параметры
#greet_user( — параметр)
#greet_user('jesse — аргумент')
#термины «аргумент» и «параметр» используются как синонимы.

#Передача аргументов
#Позиционные аргументы
#аргументу должен быть поставлен параметр  в соответствии  , определении функции
def describe_pet(animal_type, pet_name):
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")
describe_pet('hamster', 'harry')
#Многократные вызовы функций
describe_pet('dog','willie')
#Именованные аргументы
#Именованный аргумент представляет собой пару «имя-значение», передаваемую
#функции
describe_pet(animal_type='hamster', pet_name='harry')

#Значения по умолчанию
def describe_pet(pet_name, animal_type2='dog'):
    print(f"\nI have a {animal_type2}.")
    print(f"My {animal_type2}'s name is {pet_name.title()}.")
#describe_pet(pet_name='willie') #упрощ вар describe_pet('willie')
#Если теперь функция будет вызвана без указания
# animal_type, Python знает, что для этого параметра следует использовать значе-
# ние 'dog':
describe_pet(pet_name='harry', animal_type2='hamster') #вывод о другом животном

# ПРИМЕЧАНИЕ Если вы используете значения по умолчанию, все параметры со зна-
# чением по умолчанию должны следовать после параметров, у которых значений по
# умолчанию нет. Это необходимо для того, чтобы Python правильно интерпретировал
# позиционные аргументы.

#Эквивалентные вызовы функций
# Возьмем следующий оператор describe_pets()
# с одним значением по умолчанию:
# def describe_pet(pet_name, animal_type='dog'):
# Пес по имени Вилли.
# describe_pet('willie')
# describe_pet(pet_name='willie')
# # Хомяк по имени Гарри.
# describe_pet('harry', 'hamster')
# describe_pet(pet_name='harry', animal_type='hamster')
# describe_pet(animal_type='hamster', pet_name='harry')

#Возвращаемое значение
# Значение, возвращаемое функцией, называется возвращаемым значением. Команда
# return

#Возвращение простого значения
# Рассмотрим функцию, которая получает имя и фамилию и возвращает аккуратно
# отформатированное полное имя:
# formatted_name.py
#  def get_formatted_name(first_name, last_name):
#  """Возвращает аккуратно отформатированное полное имя."""
#  full_name = f"{first_name} {last_name}"
#  return full_name.title()
#  musician = get_formatted_name('jimi', 'hendrix')
#  print(musician)

# Необязательные аргументы
# def get_formatted_name(first_name, middle_name, last_name):
#     """Возвращает аккуратно отформатированное полное имя."""
#     full_name = f"{first_name} {middle_name} {last_name}"
#     return full_name.title()
#
#
# musician = get_formatted_name('john', 'lee', 'hooker')
# print(musician)
#ИЛИ
# def get_formatted_name(first_name, last_name, middle_name=''):
#Второе имя не обязательно, поэтому оно находится на последнем месте в опреде-
#лении, а его значением по умолчанию является пустая строка
#     """Возвращает аккуратно отформатированное полное имя."""
#
#   if middle_name:
#     full_name = f"{first_name} {middle_name} {last_name}"
#если при вызове задан аргумент второго имени, middle_name дает результат True
#   else:
#Если второе имя не указано, то пустая
#строка не проходит проверку if и выполняет блок else
# full_name = f"{first_name} {last_name}"
# return full_name.title()
# Возвращаемое
# значение
# 153
# musician = get_formatted_name('jimi', 'hendrix')
# print(musician)
#
# ❹ musician = get_formatted_name('john', 'hooker', 'lee')
# print(musician)

#Возвращение словаря
#def build_person(first_name, last_name):
# """Возвращает словарь с информацией о человеке."""
# person = {'first': first_name, 'last': last_name}
# return person
#
# musician = build_person('jimi', 'hendrix')
# print(musician)
#Вывод {'first': 'jimi', 'last': 'hendrix'}
#ИЛИ
# def build_person(first_name, last_name):
#  """Возвращает словарь с информацией о человеке."""
#  person = {'first': first_name, 'last': last_name}
#  if age:
#  person['age'] = age
#  return person
# musician = build_person('jimi', 'hendrix', age=27)
# print(musician)
#Использование функции в цикле while
# def get_formatted_name(first_name, last_name):
#     """Возвращает аккуратно отформатированное полное имя."""
#     full_name = f"{first_name} {last_name}"
#     return full_name.title()
#
#     # Бесконечный цикл!
#
#
# Возвращаемое
# значение
# 155
# while True:
#     ❶ print("\nPlease tell me your name:")
# f_name = input("First name: ")
# l_name = input("Last name: ")
#
# formatted_name = get_formatted_name(f_name, l_name)
# print(f"\nHello, {formatted_name}!")
#Передача списка
# def greet_users(names):
#     """Вывод простого приветствия для каждого пользователя в списке."""
#     for name in names:
#         msg = f"Hello, {name.title()}!"
#     print(msg)
#
# ❶ usernames = ['hannah', 'ty', 'margot']
# greet_users(usernames)
#...
#Запрет изменения списка в функции
#Чтобы передать функции копию списка, можно поступить так:
# имя_функции(имя_списка[:])
# Синтаксис сегмента [:] создает копию списка для передачи функции































# # Список товаров, каждый товар — это словарь с названием, ценой за единицу и количеством
# tovars= [
#     {"название": "Товар 1", "цена_за_единицу": 100, "количество": 2},
#     {"название": "Товар 2", "цена_за_единицу": 150, "количество": 3},
#     {"название": "Товар 3", "цена_за_единицу": 200, "количество": 1},
# ]
#
# # Переменная для хранения суммы всех товаров
# itog = 0
#
# #print(f"{'Наименование':<15} {'Цена за единицу':<15} {'Количество':<12} {'Сумма':<10}")
# #print("-" * 55)
#
# # Обработка каждого товара
# for tovar in tovars:
#     cena = tovar["цена_за_единицу"]
#     kolvo = tovar["количество"]
#     summ = cena * kolvo
#     itog += summ
#     print(f"{tovar['название']:<15} {cena:<15} {kolvo:<12} {summ:<10}")
#
# #print("-" * 55)
# print(f"{'ИТОГО':<42} {itog}")
