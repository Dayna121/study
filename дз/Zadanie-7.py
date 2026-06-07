#T6.ч2
#+
#Задание1
# numb = int(input('Количество саниметров:'))
# print(numb // 100)
#Задание2
# school = int(input('Школьники:'))
# mandarins = int(input('Мандарины:'))
# print(f"Достанется каждому школьнику:{mandarins//school}")
# print(f'Останется в корзине: {mandarins%school}')
#задание3
minutes = int(input('Количество минут: '))
print(f'{minutes} мин - это {minutes//60} час {minutes%60} минут')
d = minutes / 24
print(round(d))