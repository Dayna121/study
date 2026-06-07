import sqlite3 as sql

import tkinter as TK
from tkinter import ttk

win = TK.Tk()
win.title('Даяна')
win.geometry("500x500")

db = sql.connect('progTK.db')
cursor = db.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS Country(city TEXT, home TEXT, town TEXT)''')
db.commit()
db.close()


def message_get():
    db = sql.connect('progTK.db')
    cursor = db.cursor()
    cursor.execute("INSERT INTO Country(city, home, town) VALUES (?,?,?)",
                   (C_Entry.get(), H_Entry.get(), T_Entry.get()))
    db.commit()
    db.close()


C_Label = ttk.Label(text='City')
C_Label.place(relx=0.3, rely=0.3, anchor='center')
C_Entry = ttk.Entry()
C_Entry.place(relx=0.55, rely=0.3, anchor='center')


H_Label = ttk.Label(text='Home')
H_Label.place(relx=0.3, rely=0.4, anchor='center')
H_Entry = ttk.Entry()
H_Entry.place(relx=0.55, rely=0.4, anchor='center')

T_Label = ttk.Label(text='Town')
T_Label.place(relx=0.3, rely=0.5, anchor='center')
T_Entry = ttk.Entry()
T_Entry.place(relx=0.55, rely=0.5, anchor='center')

button = ttk.Button(text='GET TEXT', width=15, command=message_get)
button.place(relx=0.55, rely=0.6, anchor='center')

win.mainloop()