# def fullName():
#     names = []
#     fams = []
#     years = []
#
#     while True:
#         name = input("Введите имя: ")
#         fam = input("Введите фамилию: ")
#         year = input("Введите возраст: ")
#         print("----------------")
#         if name == "end":
#             break
#         names.append(name)
#         fams.append(fam)
#         years.append(year)
#
#
#
# fullName()

# добавляем словарь

# список картежей

# def fullName():
#     users = {}  # Создаем словарь для пользователей
#
#     while True:
#         name = input("Введите имя: ")
#         if name == "end":
#             break
#         fam = input("Введите фамилию: ")
#         year = input("Введите возраст: ")
#         print("----------------")
#
#         # Сохраняем информацию о пользователе в словаре
#         users[f"{name} {fam}"] = year
#
#     # Выводим приветствие для каждого пользователя
#     for user, age in users.items():
#         print(f"Привет, {user}, тебе {age} лет")
#
#
# fullName()


def fullName():
    users = []  # Создаем список для хранения кортежей пользователей

    while True:
        name = input("Введите имя: ")
        if name == "end":
            break
        fam = input("Введите фамилию: ")
        year = input("Введите возраст: ")
        print("----------------")

        # Добавляем кортеж (имя, фамилия, возраст) в список
        users.append((name, fam, year))

    # Выводим приветствие для каждого пользователя
    for user in users:
        print(f"Привет, {user[0]} {user[1]}, тебе {user[2]} лет")

    print(users)

fullName()

