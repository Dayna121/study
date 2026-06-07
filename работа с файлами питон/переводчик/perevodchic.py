# окно с люб сайта люьой текст наж пер и др окно
# каждое слово по отдел перевод
from tkinter import *
from tkinter import messagebox
import os
with open('C:\\Users\\User1\\Desktop\\per\\aa1.txt','r') as file:
    stroki = file.read() # перемееной строки присваивается файл и читает его
window = Tk()
window.title("Переводчик Даяна") # создается окно с именем
window.geometry('500x300') # параметры окна
#перевод на англ
slovar = {} # пустой словарь
slovar2 = {} # пустой словарь 2
def perevod_eng(engword): # функция с переменной англ слов
    # print(engword)
    message1 = slovar2.get(engword)
    if message1 == None:
        message1 = 'нет перевода'
    return message1

def perevod2_eng():
    res1 = txt1.get()
    per1 = perevod_eng(res1)
    lbl2.configure(text=per1)
#-----------------------------------------------
#перевод на русс
def perevod(ruword):
    message = slovar.get(ruword)
    if message == None:
        message = 'нет перевода'
    return message

# rus = input("введите слово на русском:")
# print(perevod(rus))

def perevod2():
    res = txt.get()
    per = perevod(res)
    lbl3.configure(text=per)
#-----------------------------------------------

splittext = stroki.split("\n")
index = 0
for s in splittext:
    splittext[index] = s.replace("\t", " ")
    index += 1

lbl1 = Label(window, text='Введите слово которое хотите перевести')
lbl1.grid(column=0, row=0)

txt = Entry(window, width=15)
txt.grid(column=0, row=1)

#перевод на англ

index = 1
while index < len(splittext):
    slovar2[splittext[index-1]] = splittext[index]
    index += 2
print(slovar2)

btn = Button(window, text="Перевод на английский", command=perevod2)
btn.grid(column=0    , row=2)

lbl3 = Label(window, text='')
lbl3.grid(column=0, row=3)

#-----------------------------------------------------------------------
txt1 = Entry(window, width=15)
txt1.grid(column=1, row=1)

btn = Button(window, text="Перевод на русский", command=perevod2_eng)
btn.grid(column=1, row=2)
lbl2 = Label(window, text='')
lbl2.grid(column=1, row=3)
#перевод на русс
index = 1
while index < len(splittext):
    slovar[splittext[index]] = splittext[index-1]
    index += 2
print(slovar)
window.mainloop()