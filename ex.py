# import sqlite3 as sql

import tkinter as TK
#from numbers import Number
from tkinter import ttk


#одна ввыводная форма для аналитиков другая менеджеров
#иправить ошибку емэйл и другие
#уточнить тип компании
#адрес компании обычно имеются ввиду два
#изменить лого компании каждый загружает картинку вместо ввода . сделать ограницение по формату лого это стандартная функция питона напр джпг зараннее подготовить несколько лого
#https://metanit.com/python/tkinter/1.2.php
Company_type = []
Company_name = []
Fio_director = []
Adres = []
INN = []
number = []
Email = []
Logo = []
Raiting = []
Local = []
Hrpfnrs = []

win = TK.Tk()
win.title("Матюкова")
win.geometry("900x900")
win.iconbitmap(default="intp.ico")

# def message_get():
#     db = sql.connect('dem-ex.db')
#     cursor = db.cursor()
#     cursor.execute("INSERT INTO Company(Company_type,Company_name,Fio_director,Adres,INN,number,Email,Raiting,Local,Hrpfnrs)"
#                    " VALUES (?,?,?,?,?,?,?,?,?,?)",
#                    (CT_Entry.get(),CN_Entry.get(),CN_Entry.get(),Adres_Entry.get(),INN_Entry.get(),Number_Entry.get(),Email_Entry.get(),Rating_Entry.get(),Local_Entry.get(),Hrpfnrs_Entry.get()))
#     db.commit()
#     db.close()

# db = sql.connect('progTK.db')
# cursor = db.cursor()
# cursor.execute('''CREATE TABLE IF NOT EXISTS Country(city TEXT, home TEXT, town TEXT)''')
# db.commit()
# db.close()

#Company_type
CT_Label = ttk.Label(text='Тип компании(уточнить)')
CT_Label.place(relx=0.2, rely=0.1, anchor='center')
CT_Entry = ttk.Entry()
CT_Entry.place(relx=0.33, rely=0.1, anchor='center')
#Company_name
CN_Label = ttk.Label(text='Название компании')
CN_Label.place(relx=0.2, rely=0.2, anchor='center')
CN_Entry = ttk.Entry()
CN_Entry.place(relx=0.34, rely=0.2, anchor='center')
#Fio_director
Fio_Label = ttk.Label(text='Ф.И.О директора')
Fio_Label.place(relx=0.2, rely=0.3, anchor='center')
Fio_Entry = ttk.Entry()
Fio_Entry.place(relx=0.33, rely=0.3, anchor='center')
#Adres
Adres_Label = ttk.Label(text='Адрес компании')
Adres_Label.place(relx=0.2, rely=0.4, anchor='center')
Adres_Entry = ttk.Entry()
Adres_Entry.place(relx=0.33, rely=0.4, anchor='center')
#INN
INN_Label = ttk.Label(text='ИНН компании')
INN_Label.place(relx=0.2, rely=0.5, anchor='center')
INN_Entry = ttk.Entry()
INN_Entry.place(relx=0.33, rely=0.5, anchor='center')
#Number
Number_Label = ttk.Label(text='Номер телефона')
Number_Label.place(relx=0.2, rely=0.6, anchor='center')
Number_Entry = ttk.Entry()
Number_Entry.place(relx=0.33, rely=0.6, anchor='center')
#Email
Email_Label = ttk.Label(text='Eмейл компании')
Email_Label.place(relx=0.2, rely=0.7, anchor='center')
Email_Entry = ttk.Entry()
Email_Entry.place(relx=0.33, rely=0.7, anchor='center')
# #Logo
# Logo_Label = ttk.Label(text='Лого компании')
# Logo_Label.place(relx=0.2, rely=0.8, anchor='center')
# Logo_Entry = ttk.Entry()
# Logo_Entry.place(relx=0.33, rely=0.8, anchor='center')
#Raiting
Rating_Label = ttk.Label(text='Рейтинг компании')
Rating_Label.place(relx=0.2, rely=0.8, anchor='center')
Rating_Entry = ttk.Entry()
Rating_Entry.place(relx=0.33, rely=0.8, anchor='center')

#Local
Local_Label = ttk.Label(text='Места компании')
Local_Label.place(relx=0.5, rely=0.1, anchor='center')
Local_Entry = ttk.Entry()
Local_Entry.place(relx=0.66, rely=0.1, anchor='center')
#Hrpfnrs
Hrpfnrs_Label = ttk.Label(text='ИРПДПРС компании')
Hrpfnrs_Label.place(relx=0.5, rely=0.2, anchor='center')
Hrpfnrs_Entry = ttk.Entry()
Hrpfnrs_Entry.place(relx=0.66, rely=0.2, anchor='center')

#Button
# button = ttk.Button(text='GET TEXT', width=15, command=message_get)
# button.place(relx=0.66, rely=0.3, anchor='center')




# db = sql.connect('DEM-EX.db')
# cursor = db.cursor()
# db.commit()
# db.close()


win.mainloop()




