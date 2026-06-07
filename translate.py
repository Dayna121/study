from tkinter import *
from tkinter import scrolledtext
import os
with open('C:\\Users\\User1\\Desktop\\per\\aa1.txt','r') as file:
    stroki = file.read()

slovar2 = {}
splittext = stroki.split("\n")

index = 0
while index < len(splittext):
    slovar2[splittext[index]] = splittext[index+1]
    index += 2

window = Tk()
window.title("Переводчик Даяна")
window.geometry('700x300')

def clicked():
    texten = txt.get("1.0", END)
    textenSpis = texten.split()
    res = ""
    for a in textenSpis:
        slovar2 = texten

        res += perevodc + " "
        if slovar2 == stroki:
            slovar2 = txt2
            print(txt2)
        else:
            print("Такого слова нет в словаре")
    print(res)

# подключим функцию clicked к кнопке кнопке
btn = Button(window, text="Перевод на русский", command=clicked)
btn.grid(column=0, row=1)

txt = scrolledtext.ScrolledText(window, width=40, height=10)
txt.grid(column=0, row=0)

txt2 = scrolledtext.ScrolledText(window, width=40, height=10)
txt2.grid(column=1, row=0)

window.mainloop()