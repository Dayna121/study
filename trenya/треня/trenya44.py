
list4 = [ [1, 9, 3, 7, 32, 6, 23], [4, [0, 2, 6, 4, 7, 8] ], [ [40, 100], 55, [1, 50], 67 ] ]

# print(list4)

# print("Алексей", list4[2][0][0])
# print("Даяна", list4[2][0][0])

# for l in list4:
#     print(l)

for level0 in list4:
    print(level0)

    if isinstance(level0, list):
        print("Это список - делаем вложенный цикл")
    else:
        print("Просто выводим значение переменной на экран, значение =", level0)