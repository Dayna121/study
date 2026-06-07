import sys
import os
from database import db_create_table, db_command
from tkinter import *
from tkinter import ttk
from tkinter import filedialog, messagebox


filter_list = ["", "", "", "", ""]
select_product = (None,)
select_order = (None,)



class Root(Tk):
    def __init__(self):
        super().__init__()
        self.title(title)
        self.ico =PhotoImage(file=icon)
        self.iconphoto(False,self.ico,self.ico)
        self.geometry(geometry)
        self.resizable(False,False)
        self.configure(bg='#FFFFFF')

        style = ttk.Style()
        style.configure("TNotebook", background="#FFFFFF", font="{Times New Roman} 14", padding=10)
        style.configure("TLabel", backround="#FFFFFF",font="{Times New Roman} 14", padding=10)
        style.configure("TFrame", backround="#FFFFFF",font="{Times New Roman} 14")
        style.configure("TLabelframe", backround="#FFFFFF",font="{Times New Roman} 14")
        style.configure("TLabelframe.Label", backround="#FFFFFF",font="{Times New Roman} 14")
        style.configure("TCombobox", backround="#FFFFFF",font="{Times New Roman} 14")
        style.configure("TButton", background="#00FA9A", font="{Times New Roman} 14")


def restart_program():
    answer = messagebox.askyesno("Выход", "Вы уверены?")
    if answer:
        #перезапуск программы
        os.execv(sys.executable, [sys.executable] + sys.argv)

# Функция сортировки при нажатии на шапку таблицы
def sort_column(tree,col,reverse):
    #Получаем данные
    data = []
    for child in tree.get_children():
        try:
            int(tree.set(child,col))
        except ValueError:
            data.append((tree.set(child,col), child))
        else:
            data.append((int(tree.set(child,col)), child))
    print(data)
    data.sort(reverse=reverse)
    for index, (_, child) in enumerate(data):
        tree.move(child,"",index)
        print(index, (_, child))
    tree.heading(col,command=lambda: sort_column(tree, col, not reverse))

#query - запрос
#Функция поиска
def filter_data(query, tree, table, index):
    global filter_list

    is query.lower() == 'все':
        query = ""
    filter_list[index] = query
    tree.delete(*tree.get_children())
    for row in db_command.get_table(table):
        if all(i in str(row).lower() for i in filter_list):
            tree.insert("", "end", values=row)

# Получаем данные из таблицы по клику
def on_row_click_product(event, tree):
    global select_product
    selected_item = tree.selection()
    select_product = tree.item(selected_item, "values")

#Получаем данные из таблицы по клику
def on_row_click_order(event,tree):
    global select_order
    select_item = tree.selection()
    select_order = tree.item(select_item,'values')

#Удалить строку из БД























































def main():
    window_entry().mainloop()


if __name__ == '__main__':
    db_create_table.create_table()
    main()