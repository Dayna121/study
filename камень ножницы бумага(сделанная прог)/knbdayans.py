import random
from tkinter import *
from tkinter import messagebox

kolRound = 0

def game(user):
    global kolRound
    kolRound += 1
    print(kolRound)

    comp = random.randint(1, 3)

    if user == comp:
        resRound = "Ничья"
    elif user == 1 and comp == 2:
        resRound = "Победа игрока"
    elif user == 2 and comp == 3:
        resRound = "Победа игрока"
    elif user == 3 and comp == 1:
        resRound = "Победа игрока"
    else:
        resRound = "Победа компьютера"

    nadpis = ["камень", "ножницы", "бумага"]

    resFull = "Игрок выбрал: " + nadpis[user-1] + ",\n компьютер выбрал: " + nadpis[comp-1] + "\n " + resRound

    lblRes.configure(text=resFull)

def player_choice1():
    game(1)

def player_choice2():
    game(2)

def player_choice3():
    game(3)

window = Tk()
window.geometry('400x200')
window.title("Камень ножницы бумага")

btn1 = Button(window, text='Камень', command=player_choice1)
btn1.grid(column=0, row=1)

btn2 = Button(window, text='Ножницы', command=player_choice2)
btn2.grid(column=1, row=1)

btn3 = Button(window, text='Бумага', command=player_choice3)
btn3.grid(column=2, row=1)

lblRes = Label(window, text="")
lblRes.grid(column=1, row=2)

lblResChampUser = Label(window, text="Побед игрока")
lblResChampUser.grid(column=0, row=3)

lblResChampComp = Label(window, text="Побед компьютера")
lblResChampComp.grid(column=1, row=3)

lblResChampN = Label(window, text="Количество ничьей")
lblResChampN.grid(column=2, row=3)

window.mainloop()