#3.8 повидать мир вспомните хотя бы пять стран в которых вам хотелось бы побывать
# сохраните названия стран в списке. Список должен находиться в алфавитном порядке. Вывести. исп sorted() в алфавитном порядке без изменения списка
# вывести в обратном алф порядке с помощ сортед без изменения списка.
# измените порядок элементов вызовом reverse()
# измениет порядок снова вызовом реверс. Вывод
# отсортировать список в алфавитном порядке sort()
# вызовите sort() для перестановки элементов списка в обратном алф порядке . вывод
#1
strans = ["Япония","Америка", "Китай", "Южная Корея"]
print("not sorted", strans)
#используйте sorted для вывода списка в алфавитном порядке без изменения списка
print("sorted", sorted(strans))
#2

print("sorted+reverse")
print(sorted(strans, reverse=True))
#3
# измените порядое элементов вызовом reverse(). Выведите список чтобы показать что элементы следуют в другом порядке
strans.reverse()
print(strans)
#4
# измените порядок снова reverse(). Выведите список чтобы показать что список вернулся к исходному порядку
strans.reverse()
print(strans)
#5
#отсортируйте список в алфавитном порядке вызовом sort(). Выведите список чтобы показать что элементы следуют в другом порядке
#!!!!!!!!!!!!!!!
strans2 = ['Japan', 'America', 'China', 'South Korea']
print("sort", strans2.sort(reverse=True))
print(".......................................................................................")
#3.9 в книга_задание1
#3.10
#4.1 Пицца Вспомните по крайней мере три названия ваших любимых пицц.Сохрвниет их в списке
#и используйте цикл for для вывода всех названий
pizzas = ['pizza1', 'pizza2', 'pizza3']
for pizza in pizzas:
    print("I like", pizza)
    print("i really like pizza")
#1 измените цикл for так чтобы вместо простого назввания пиццывыводилось сообщение включ это название. Для каждого названия вывод стоки " i like pepperoni pizza"
#2добавьте в конец прогарммы стоку завершающую сообщением "i really like pizza"
# 4.2 Животное создайте список из трех и более жтивотных обладающих общей характеристикой. используйте цикл for для вывода названия всех животных
animals = ['lion', 'tiger', 'puma']
for animal in animals:
    print(animal, "really danger animal")
    print("any of", animal, 'dangerous')
#1 измените программау так чтобы вместо простого названия выводилось сообщение включ название напр "a dog would make a great pet"
#2 добавьте в конец строку с описанием общего свойства "any of these animals would make a great pet"
#4.3 считаем до 20. используйте цикл for  для вывода чисел 1 до 20 включительно
numbers = range(1, 21)
for number in numbers:
    print(number)
    n = number
#4.6 нечетные числа. выведите спомощ фор нечетн числа от 1 до 20
    if n % 2 != 0:
        print('нечетные числа:', n)
#4.7 тройки  создайте список чисел кратных трем в диапозоне от 3 до 30 и выведите спосщ фор
numbers3 = [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
for num in numbers3:
    print(num)
#4.8 кубы результ возвед чисал в третью степень называется кубом. напр куб 2 запис 2**3. созд список от 1 до 10 куб в цикле фор
cubs = range(1, 11)
for cub in cubs:
    cub1 = cub ** 3
    print(cub1)

#4.10 сегменты. добавьте в конец одной из групп программ фрагмент:
#1 вывод ссобщения и первых трех элементов списка
spis = ['white', 'black', 'green', 'blue', 'pink', 'red', 'yellow']
print("The irst three items in the list are:", spis[0:3])
print("Three items from the middle of the list are:", spis[2:5])
print("The last thee items in the list are:", spis[4:])
#4.11
#4.13
Shvedskii_stol = ("pizza", "salat", "pasta", "sup", "beer")
for stol in Shvedskii_stol:
    print(stol)
#Shvedskii_stol[0] = "plov"
Shvedskii_stol = ("pizza", "plov", "pasta", "sup", "voda")
for stol in Shvedskii_stol:
    print(stol)
#-------------------------------------------------
#стиль кода 4.15
#---
#5.3-5.4
alien_colors = 'green', 'yellow', 'red'
# if alien_colors == 'green':
#     print("you win 5 points")
# #if alien_colors != 'green':
# #    print("you win 10 points")
# else:
#     print("you win 10 points")
#5.5
# if alien_colors == 'green':
#     print("you win 5 points")
# elif alien_colors == "yellow":
#     print("you win 10 points")
# else:
#     print("you win 15 points")
#5.6

age = int(input())
if age < 2:
    print("младенец")
elif age >= 2 and age < 4:
    print("малыш")
elif age >= 4 and age < 13:
    print("ребенок")
elif age >= 13 and age < 20:
    print("подросток")
elif age >= 29 and age < 65:
    print("взрослый")
else:
    print("пожилой человек")
#5.7
fruits = ['apple', 'banan', 'watermelon']
if fruits == 'apple':
    print('you really love apple')
if fruits != 'apple':
    print(' ok')
