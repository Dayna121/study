from tkinter import *
import random
from tkinter import messagebox

def gameKNB():
    
def clikedKamen():
    lbl2.configure(text = "камень")

def clikedNojnici():
    lbl2.configure(text = "ножницы")

def clikedBymaga():
    lbl2.configure(text = "бумага")

#-------------------------------------------------------
window = Tk() # создание объекта окна
window.title("ИГРА Камень Ножницы Бумага") # создание титула окна
window.geometry('500x250') # установка размера окна
#--------------------------------------------------------
lbl1 = Label(window, text='Выберите: Камень, Ножницы, Бумага\n') # добавление надписи и привязка к первой вкладке
lbl1.grid(column=1, row=2) # формирование расположения
btn1 = Button(window, text = "Камень", command = clikedKamen)
btn1.grid(column=0, row=3, padx = 10)
#------------------------------
btn2 = Button(window, text="Ножницы", command = clikedNojnici)
btn2.grid(column=1, row=3, padx = 15)
lbl2 = Label(window)
lbl2.grid(column = 1, row = 4)
#------------------------------
btn3 = Button(window, text="Бумага", command = clikedBymaga)
btn3.grid(column=2, row=3)
window.mainloop()