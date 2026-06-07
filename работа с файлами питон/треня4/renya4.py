
list4 = [ [1, 9, 3, 7, 32, 6, 23], [4, [0,2,6,4,7,8] ], [ [40, 100], 55, [1, 50] ] ]

# for chislo in list4:
#     if isinstance(chislo, list):
#         #print("Это список - делаем вложенный цикл")
#         for c in chislo:
#             print(c)
# for chislo in list4:
#     for c in chislo:
#         print(c)
#         for d in c:
#             print(d)
#             if isinstance(d, list):
#                 print("Это список - делаем вложенный цикл")
#             else:
#                 print("Просто выводим значение переменной на экран, значение =", d)
for level0 in list4:
    if isinstance(level0, list):
        for level1 in level0:
            if isinstance(level1, list):
                for level2 in level1:
                    if isinstance(level2, list):
                        print(level2)
                    else:
                        print(level2)
            else:
                print(level1)
    else:
        print(level0)