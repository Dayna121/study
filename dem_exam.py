from tkinter import *
from tkinter import ttk
import tkinter.font as font
import db_create_table


class Root(Tk):
    def __init__(self, title, geometry, icon='Icon.png'):
        super().__init__()
        self.title(title)
        #self.iconphoto(False, PhotoImage(file='Icon.png'))
        self.geometry(geometry)
        self.resizable(False, False)
        self.configure(bg='#FFFFFF')


def open_guestWin():
    root = Root('Режим гостя', '800x800')

    columns = ("Company_type", "Company_name", "Fio_director")

    tree = ttk.Treeview(root, columns=columns, show="headings")
    tree.pack(fill=BOTH, expand=1)
    tree.heading("Company_type", text="...")
    tree.heading("Company_name", text="...")
    tree.heading("Fio_director", text="...")

    root.mainloop()


def open_enterWin():
    win.destroy()
    root2 = Root('Главная', '800x800')

    notebook = ttk.Notebook(root2)
    notebook.pack(expand=True, fill=BOTH)

    # создаем пару фреймвов
    frame1 = ttk.Frame(notebook)
    frame2 = ttk.Frame(notebook)
    frame3 = ttk.Frame(notebook)
    frame4 = ttk.Frame(notebook)

    frame1.pack(fill=BOTH, expand=True)
    frame2.pack(fill=BOTH, expand=True)
    frame3.pack(fill=BOTH, expand=True)
    frame4.pack(fill=BOTH, expand=True)

    # добавляем фреймы в качестве вкладок
    notebook.add(frame1, text="Товары")
    notebook.add(frame2, text="Заказы")
    notebook.add(frame3, text="Пользователи")
    notebook.add(frame4, text="Пункты выдачи")
    #notebook.hide(frame2)
    root2.mainloop()


def main():
    global win
    win = Root('Окно входа', '350x180')
    padx =5
    pady=5

    #LABLE
    custom_font = font.Font(family="Times New Roman", size=16)
    Label(win, text="ООО «Обувь» ", font=custom_font, bg='#FFFFFF').grid(row=0,column=0,columnspan=3,
                                                                         padx=padx,pady=pady)
    Label(win, text="Логин:", font=custom_font, bg='#FFFFFF').grid(row=1,column=0,
                                                                         padx=padx,pady=pady)
    Label(win, text="Пароль:", font=custom_font, bg='#FFFFFF').grid(row=2,column=0,
                                                                         padx=padx,pady=pady)

    #ENTRY
    using_font_resize = Entry(font=custom_font, background='#FFFFFF')
    using_font_resize.grid(row=1,column=1,columnspan=2,padx=padx,pady=pady)
    using_font_resize = Entry(font=custom_font, background='#FFFFFF')
    using_font_resize.grid(row=2,column=1,columnspan=2,padx=padx,pady=pady)

    #BUTTON
    myFont = font.Font(family='Times New Roman', size=16, weight='bold')
    button = Button(win, text='Вход', bg='#00FA9A', fg='#ffffff', command=open_enterWin)
    button['font'] = myFont
    button.grid(row=3,column=1,padx=padx,pady=pady)

    button2 = Button(win, text='Гость', bg='#00FA9A', fg='#ffffff', command=open_guestWin)
    button2['font'] = myFont
    button2.grid(row=3,column=2,padx=padx,pady=pady)

    win.mainloop()


if __name__ == '__main__':
    db_create_table.create_table()
    main()
