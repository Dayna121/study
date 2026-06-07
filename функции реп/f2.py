# Создайте функцию fio(surname, name, patronymic), которая принимает
# три параметра:
# surname – фамилия человека;
# name – имя человека;
# patronymic – отчество человека;
# а затем выводит на печать ФИО человека (начальные буквы).
# Предусмотрите в программе, чтобы все три буквы в ФИО должны иметь
# верхний регистр.

def fio(surname,name,patronymic):
    print(surname[0].upper() + name[0].upper() + patronymic[0].upper())
fio(input(),input(), input())