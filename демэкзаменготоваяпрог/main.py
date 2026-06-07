import sys
import os
import shutil  # модуль для работы с файлами

from tkinter import *
from tkinter import ttk
from tkinter import filedialog, messagebox

from PIL import Image, ImageTk
from database import db_create_table, db_command


filter_list = ["", "", "", "", ""]  # поиск и 4 категории по порядку
select_product = (None,)  # строка с данными из таблицы с товарами
select_order = (None,)  # строка с данными из таблицы с заказами


class Root(Tk):
    def __init__(self, title, geometry, icon='icon.png'):
        super().__init__()
        self.title(title)
        self.ico = PhotoImage(file=icon)
        self.iconphoto(False, self.ico, self.ico)
        self.geometry(geometry)
        self.resizable(False, False)
        self.configure(bg='#FFFFFF')

        # задаём стили для виджетов
        style = ttk.Style()
        style.configure("TNotebook", background="#FFFFFF", font="{Times New Roman} 14", padding=10)
        style.configure("TLabel", background="#FFFFFF", font="{Times New Roman} 14", padding=10)
        style.configure("TFrame", background="#FFFFFF", font="{Times New Roman} 14")
        style.configure("TLabelframe", background="#FFFFFF", font="{Times New Roman} 14")
        style.configure("TLabelframe.Label", background="#FFFFFF", font="{Times New Roman} 14")
        style.configure("TCombobox", background="#FFFFFF", font="{Times New Roman} 14")
        style.configure("TButton", background="#00FA9A", font="{Times New Roman} 14")


def restart_program():
    answer = messagebox.askyesno("Выход", "Вы уверены, что хотите вернуться на окно входа?")#askyesno — функция модуля tkinter.messagebox в Python, которая отображает диалоговое окно с двумя кнопками «Да» и «Нет».
    if answer:
        # Перезапуск программы
        os.execv(sys.executable, [sys.executable] + sys.argv) #?


# Функция сортировки при нажатии на шапку таблицы
def sort_column(tree, col, reverse):
    # получаем данные
    data = []
    for child in tree.get_children(): #Для получения элементов верхнего уровня (корневых элементов) — вызов метода без аргументов
        try:
            int(tree.set(child, col))
        except ValueError:  # если ошибка, т.е. данные НЕ содержат целое число
            data.append((tree.set(child, col), child)) #tree.set?
        else:
            data.append((int(tree.set(child, col)), child))  # преобразуем данные в целое число и добавляем в таблицу
    print(data)
    # сортируем данные
    data.sort(reverse=reverse)
    # перебираем данные
    for index, (_, child) in enumerate(data): # enumerate позволяет перечислять элементы итерируемого объекта вместе с их индексами.
        # перемещаем данные на новые строки
        tree.move(child, "", index) #move - перемещаем данные
        print(index, (_, child))
    # меняем значение reverse для данного поля таблицы на противоположное
    tree.heading(col, command=lambda: sort_column(tree, col, not reverse))


# Функция поиска
def filter_data(query, tree, table, index):
    global filter_list

    if query.lower() == 'все':
        query = ""  # задаём пустую строку для отображения всех данных
    # print(filter_list)
    filter_list[index] = query  # добавляем искомый запрос в список по индексу
    tree.delete(*tree.get_children())  # Очистить таблицу
    # заполняем таблицу новыми данными согласно поисковому запросу
    for row in db_command.get_table(table):
        # проверяем содержатся ли искомые слова в строке из БД
        if all(i in str(row).lower() for i in filter_list):#all?
            tree.insert("", "end", values=row)   # отображаем её в таблице


# Получаем данные из таблицы по клику
def on_row_click_product(event, tree):
    global select_product
    selected_item = tree.selection()  # возвращает кортеж с ID выбранных строк
    select_product = tree.item(selected_item, "values")  # получаем кортеж с данными из строки


# Получаем данные из таблицы по клику
def on_row_click_order(event, tree):
    global select_order
    selected_item = tree.selection()  # возвращает кортеж с ID выбранных строк
    select_order = tree.item(selected_item, "values")  # получаем кортеж с данными из строки


# Удалить строку из БД
def delete_row(tree, table, cell, info):
    # если удаляем заказ ИЛИ удаляем товар и артикула нет в списке артикулов из таблицы заказы, то
    if info == 'заказ' or not any(cell in i[1] for i in db_command.get_table('orders')):#any?
        if cell is None:
            messagebox.showinfo(F"Удаление {info}а из БД", F"Выберите {info} для удаления")#showinfo — функция из модуля tkinter.messagebox в Python, которая отображает окно с информацией.
        else:
            if messagebox.askyesno(F"Удаление {info}а из БД", F"Удалить {info} № {cell} из БД?\nЭто действие НЕ ОБРАТИМО!"):
                db_command.delete_data(tree, table, cell)
                messagebox.showinfo(F"Удаление {info}а из БД", F"{info.title()} № {cell} успешно удалён!")
    else:
        messagebox.showwarning("Предупреждение", F"Товар № {cell} удалить нельзя. Он уже есть в заказах.")#showwarning — функция модуля warnings в Python, которая отображает сообщение предупреждения во время выполнения программы.


def window_entry():
    window = Root('Окно входа', '300x190')

    ttk.Label(text='ООО "Обувь"').grid(row=0, column=0, columnspan=3)
    ttk.Label(text="Логин:").grid(row=1, column=0)
    ttk.Label(text="Пароль:").grid(row=2, column=0)

    input_login = ttk.Entry()
    input_login.grid(row=1, column=1, columnspan=2, padx=10, pady=10)
    input_password = ttk.Entry()
    input_password.grid(row=2, column=1, columnspan=2, padx=10, pady=10)

    btn_guest = ttk.Button(text='Гость',
                           command=lambda: window_main(window, db_command.authorize(input_login.get(),
                                                                                    input_password.get())))
    btn_guest.grid(row=3, column=1, padx=5, pady=5)
    btn_entry = ttk.Button(text='Вход',
                           command=lambda: window_main(window, db_command.authorize(input_login.get(),
                                                                                    input_password.get())))
    btn_entry.grid(row=3, column=2, padx=5, pady=5)

    return window


def window_main(win_entry, user):
    win_entry.destroy()  # уничтожить окно
    window = Root('Главная', '1500x900')

    btn = ttk.Button(window, text='Вернуться на окно входа', command=restart_program)
    btn.grid(row=0, column=0, sticky='ne', padx=10, pady=10)

    notebook = ttk.Notebook(window)
    notebook.grid(row=1, column=0, sticky='n', padx=10, pady=10)

    frame_products = ttk.Frame(notebook)
    frame_orders = ttk.Frame(notebook)
    frame_points = ttk.Frame(notebook)
    frame_users = ttk.Frame(notebook)

    match user[0][0]:
        case 'Администратор':  # администратор
            window.title('ООО "Обувь" - администратор')
            notebook.add(frame_products, text="Товары")
            products(frame_products, user)
            notebook.add(frame_orders, text="Заказы")
            orders(frame_orders, user)
            notebook.add(frame_points, text="Пункты выдачи")
            points(frame_points, user)
            notebook.add(frame_users, text="Пользователи")
            users(frame_users, user)
        case 'Менеджер':  # менеджер
            window.title('ООО "Обувь" - менеджер')
            notebook.add(frame_products, text="Товары")
            products(frame_products, user)
            notebook.add(frame_orders, text="Заказы")
            orders(frame_orders, user)
            notebook.add(frame_points, text="Пункты выдачи")
            points(frame_points, user)
        case 'Авторизированный клиент':  # клиент
            window.title('ООО "Обувь" - авторизованный клиент')
            notebook.add(frame_products, text="Товары")
            products(frame_products, user)
        case 'Гость':  # гость
            window.title('ООО "Обувь" - гость')
            notebook.add(frame_products, text="Товары")
            products(frame_products, user)

    return window


# ТОВАРЫ
def products(tab, user):
    # автоматически расширять 4 сроку в зависимости размера таблицы
    tab.rowconfigure(5, weight=1) #Метод rowconfigure() в Tkinter (Python) позволяет настроить вес конкретной строки в системе Grid. Вес определяет, как дополнительное пространство распределяется среди строк при изменении размера окна. Чем выше вес, тем больше строка будет расширяться по сравнению с другими.

    table = 'products'

    columns = ('article',
               'product_name',
               'ed_izm',
               'price',
               'provider',
               'izgotovitel',
               'category',
               'skidka',
               'count',
               'opisanie',
               'foto')
    tree = ttk.Treeview(tab, columns=columns, show="headings")
    tree.grid(row=0, column=0, rowspan=6, sticky='ns')
    # Привязка события
    tree.bind("<<TreeviewSelect>>", lambda event: on_row_click_product(event, tree))

    tree.heading('article', text="Артикул", command=lambda: sort_column(tree, "article", False))
    tree.heading('product_name', text="Наименование", command=lambda: sort_column(tree, "product_name", False))
    tree.heading('ed_izm', text="Ед.изм.", command=lambda: sort_column(tree, "ed_izm", False))
    tree.heading('price', text="Цена", command=lambda: sort_column(tree, "price", False))
    tree.heading('provider', text="Поставщик", command=lambda: sort_column(tree, "provider", False))
    tree.heading('izgotovitel', text="Производитель", command=lambda: sort_column(tree, "izgotovitel", False))
    tree.heading('category', text="Категория", command=lambda: sort_column(tree, "category", False))
    tree.heading('skidka', text="Скидка", command=lambda: sort_column(tree, "skidka", False))
    tree.heading('count', text="Кол-во", command=lambda: sort_column(tree, "count", False))
    tree.heading('opisanie', text="Описание", command=lambda: sort_column(tree, "opisanie", False))
    tree.heading('foto', text="Фото", command=lambda: sort_column(tree, "foto", False))

    tree.column("#1", stretch=NO, width=80)
    tree.column("#2", stretch=NO, width=120)
    tree.column("#3", stretch=NO, width=80)
    tree.column("#4", stretch=NO, width=80)
    tree.column("#5", stretch=NO, width=130)
    tree.column("#6", stretch=NO, width=130)
    tree.column("#7", stretch=NO, width=130)
    tree.column("#8", stretch=NO, width=80)
    tree.column("#9", stretch=NO, width=80)
    tree.column("#10", stretch=NO, width=240)
    tree.column("#11", stretch=NO, width=50)

    # Вывод данных из БД
    tree.delete(*tree.get_children())  # Очистить таблицу
    for data in db_command.get_table(table):
        tree.insert("", 'end', values=data)

    # добавляем вертикальную прокрутку
    scrollbar = ttk.Scrollbar(tab, orient="vertical", command=tree.yview) #yview — метод в Python с библиотекой Tkinter, который позволяет изменять вертикальное положение прокручиваемого виджета
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.grid(row=0, column=1, rowspan=6, sticky="ns")

    usr_frame = ttk.LabelFrame(tab, text="Пользователь", padding=(10, 10))
    usr_frame.grid(row=0, column=2, sticky='ew', padx=10, pady=10)
    lbl = ttk.Label(usr_frame, text=user[0][1].replace(' ', '\n'))
    lbl.pack(expand=True)

    if user[0][0] in ('Администратор', 'Менеджер'):
        # Создаём LabelFrame с рамкой и заголовком
        filter_frame = ttk.LabelFrame(tab, text="Фильтр", padding=(10, 10))
        filter_frame.grid(row=1, column=2, sticky='ew', padx=10, pady=10)
        # Поиск
        search_var = StringVar()#StringVar — класс в библиотеке Tkinter, который хранит строку (тип str). Используется для динамического управления строковыми переменными,
        # lambda *args — ловит аргументы от trace_add, но не использует их
        search_var.trace_add("write", lambda *args: filter_data(search_var.get().lower(), tree, table, 0))
        ttk.Label(filter_frame, text="Поиск", anchor="center").pack(expand=True)
        ttk.Entry(filter_frame, textvariable=search_var).pack(expand=True)

        # Выпадающие фильтры
        ttk.Label(filter_frame, text="Наименование:").pack(expand=True)
        filter_name = ttk.Combobox( #Combobox — виджет в модуле Tkinter на Python, который создаёт выпадающий список.
            filter_frame,
            # формируем список с данными, преобразуем в set для удаления дубликатов и обратно в список
            values=["Все"]+list(set([prod[1] for prod in db_command.get_table(table)])),
            state="readonly"  # только выбор из списка
        )
        filter_name.pack(expand=True)
        filter_name.set("")  # начальное значение — пусто
        # при выборе
        filter_name.bind("<<ComboboxSelected>>", #bind?
                         lambda e: filter_data(filter_name.get().lower(), tree, table, 1))

        ttk.Label(filter_frame, text="Поставщик:").pack(expand=True)
        filter_provider = ttk.Combobox(
            filter_frame,
            # формируем список с данными, преобразуем в set для удаления дубликатов и обратно в список
            values=["Все"]+list(set([prod[4] for prod in db_command.get_table(table)])),
            state="readonly"  # только выбор из списка
        )
        filter_provider.pack(expand=True)
        filter_provider.set("")  # начальное значение — пусто
        # при выборе
        filter_provider.bind("<<ComboboxSelected>>",
                             lambda e: filter_data(filter_provider.get().lower(), tree, table, 2))

        ttk.Label(filter_frame, text="Производитель:").pack(expand=True)
        filter_izgotovitel = ttk.Combobox(
            filter_frame,
            # формируем список с данными, преобразуем в set для удаления дубликатов и обратно в список
            values=["Все"]+list(set([prod[5] for prod in db_command.get_table(table)])),
            state="readonly"  # только выбор из списка
        )
        filter_izgotovitel.pack(expand=True)
        filter_izgotovitel.set("")  # начальное значение — пусто
        # при выборе
        filter_izgotovitel.bind("<<ComboboxSelected>>",
                                lambda e: filter_data(filter_izgotovitel.get().lower(), tree, table, 3))

        ttk.Label(filter_frame, text="Категория:").pack(expand=True)
        filter_category = ttk.Combobox(
            filter_frame,
            # формируем список с данными, преобразуем в set для удаления дубликатов и обратно в список
            values=["Все"]+list(set([prod[6] for prod in db_command.get_table(table)])),
            state="readonly"  # только выбор из списка
        )
        filter_category.pack(expand=True)
        filter_category.set("")  # начальное значение — пусто
        # при выборе
        filter_category.bind("<<ComboboxSelected>>",
                             lambda e: filter_data(filter_category.get().lower(), tree, table, 4))

    if user[0][0] == 'Администратор':
        btn_import = ttk.Button(tab, text='Импорт товаров',
                                command=lambda: db_command.add_product(tree))
        btn_import.grid(row=2, column=2, sticky='n', padx=10, pady=10)
        btn_add = ttk.Button(tab, text='Добавить товар',
                             command=lambda: product_add_edit(tree, ('add',),
                                                              btn_import, btn_add, btn_edit, btn_del))
        btn_add.grid(row=3, column=2, sticky='n', padx=10, pady=10)
        btn_edit = ttk.Button(tab, text='Изменить товар',
                              command=lambda: product_add_edit(tree, select_product,
                                                               btn_import, btn_add, btn_edit, btn_del))
        btn_edit.grid(row=4, column=2, sticky='n', padx=10, pady=10)
        btn_del = ttk.Button(tab, text='Удалить товар',
                             command=lambda: delete_row(tree, table, select_product[0], 'товар'))
        btn_del.grid(row=5, column=2, sticky='n', padx=10, pady=10)


def product_add_edit(tree, data, btn_import, btn_add, btn_edit, btn_del):
    # делаем кнопки добавления и изменения не активными
    btn_import.config(state='disabled') #config?
    btn_add.config(state='disabled')
    btn_edit.config(state='disabled')
    btn_del.config(state='disabled')

    def on_child_close():
        # возвращаем нормальное состояние кнопок после закрытия окна
        btn_import.config(state='normal')
        btn_add.config(state='normal')
        btn_edit.config(state='normal')
        btn_del.config(state='normal')
        child.destroy()

    def upload_image():
        # Выбрать файл
        file_path = filedialog.askopenfilename( #askopenfilename- открывает диалоговое окно для выбора файла.
            title="Выберите изображение",
            filetypes=[("Изображения", "*.png *.jpg *.jpeg *.gif *.bmp")]
        )

        if not file_path:
            messagebox.showinfo("Отмена", "Файл не выбран")
            return

        # Получить имя файла
        name, ext = os.path.splitext(file_path)#os.path.splitext — функция модуля os.path в Python, которая разделяет путь к файлу на две части: всё до последней точки и всё после неё (включая саму точку).
        filename = f"{input_row_list[0].get()}{ext}"
        dest_path = os.path.join("database/images", filename)#os.path.join — функция модуля os в Python, которая объединяет пути или их части. Она учитывает особенности операционной системы и добавляет соответствующий разделитель между путями.
        # Копируем файл
        try:
            shutil.copy2(file_path, dest_path)  # copy2 сохраняет метаданные #shutil?
            messagebox.showinfo("Успех", f"Изображение сохранено в:\n{dest_path}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось скопировать файл:\n{e}")

        # сохраняем имя файла
        input_row_list[10].insert(0, filename)

    def data_save():
        upload = ([p.get() for p in input_row_list],)
        db_command.add_product(tree, add_edit=upload)
        on_child_close()

    child = Toplevel(bg='#FFFFFF')
    child.title('Карточка товара')
    child.geometry('800x510')
    child.resizable(False, False)
    # действие при закрытии окна крестиком
    child.protocol("WM_DELETE_WINDOW", on_child_close)

    try:
        # Открываем изображение
        photo = Image.open(F"database/images/{data[10]}")  # Укажите путь к вашему файлу
    except (IndexError, FileNotFoundError, IsADirectoryError, PermissionError):  # если изображения нет, то вывести картинку заглушку
        photo = Image.open("database/images/picture.png")

    photo = photo.resize((300, 200), Image.Resampling.LANCZOS)
    photo = ImageTk.PhotoImage(photo)
    lbl_img = ttk.Label(child, image=photo)
    lbl_img.image = photo
    lbl_img.grid(row=0, column=0, rowspan=6, sticky='n', padx=10, pady=10)

    # кнопка для изменения картинки
    btn_img = ttk.Button(child, text='Изменить изображение', command=upload_image)
    btn_img.grid(row=6, column=0, sticky='n', padx=10, pady=10)

    # Список для Label
    head = ['Артикул', 'Наименование', 'Ед.изм.', 'Цена', 'Поставщик',
            'Производитель', 'Категория', 'Скидка', 'Кол-во', 'Описание',
            'Фото']
    # пустой список для объектов ввода - Entry
    input_row_list = []
    for row in range(len(head)):
        ttk.Label(child, text=F"{head[row]}:").grid(row=row, column=1, sticky='w')
        input_row = ttk.Entry(child)
        input_row.grid(row=row, column=2, sticky='w')
        input_row_list.append(input_row)  # добавляем строку ввода в список

    if data[0] == 'add':  # если мы хотим добавить товар
        pass  # ничего не делаем
    elif data[0] is None:  # если мы не выбрали товар для изменения
        pass  # ничего не делаем
    else:  # если мы хотим изменить выбранный товар
        for i in zip(input_row_list, data):  # перебираем сразу оба списка #zip() — встроенная функция в Python, которая объединяет элементы нескольких итерируемых объектов (списков, кортежей, строк и других) в пары.

            i[0].insert(0, i[1])  # заполняем поля данными из выбранной строки

    # поле со скидкой
    lbl_discount = ttk.Label(child, text=F"{input_row_list[7].get()}%", font="{Times New Roman} 56")
    lbl_discount.grid(row=7, column=0, rowspan=3, sticky='n')

    # кнопки сохранить и отмена
    btn_save = ttk.Button(child, text='Сохранить', command=data_save)
    btn_save.grid(row=0, column=3, sticky='n', padx=30, pady=10)
    btn_undo = ttk.Button(child, text='Отмена', command=on_child_close)
    btn_undo.grid(row=1, column=3, sticky='n', padx=30, pady=10)

    return child


# ЗАКАЗЫ
def orders(tab, user):
    # автоматически расширять 4 сроку в зависимости размера таблицы
    tab.rowconfigure(4, weight=1) #?
    table = 'orders'

    columns = ('order_number',
               'order_article',
               'order_date',
               'delivery_date',
               'point_address',
               'fio',
               'code',
               'order_status')
    tree = ttk.Treeview(tab, columns=columns, show="headings")
    tree.grid(row=0, column=0, rowspan=5, sticky='ns')
    # Привязка события
    tree.bind("<<TreeviewSelect>>", lambda event: on_row_click_order(event, tree))

    tree.heading('order_number', text="Номер")
    tree.heading('order_article', text="Артикул")
    tree.heading('order_date', text="Дата заказа")
    tree.heading('delivery_date', text="Доставка")
    tree.heading('point_address', text="ПВ")
    tree.heading('fio', text="Клиент")
    tree.heading('code', text="Код")
    tree.heading('order_status', text="Статус")

    tree.column("#1", stretch=NO, width=80)
    tree.column("#2", stretch=NO, width=300)
    tree.column("#3", stretch=NO, width=100)
    tree.column("#4", stretch=NO, width=100)
    tree.column("#5", stretch=NO, width=50)
    tree.column("#6", stretch=NO, width=420)
    tree.column("#7", stretch=NO, width=50)
    tree.column("#8", stretch=NO, width=100)

    # Вывод данных из БД
    tree.delete(*tree.get_children())  # Очистить таблицу
    for data in db_command.get_table(table):
        tree.insert("", 'end', values=data)

    # добавляем вертикальную прокрутку
    scrollbar = ttk.Scrollbar(tab, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.grid(row=0, column=1, rowspan=5, sticky="ns")

    usr_frame = ttk.LabelFrame(tab, text="Пользователь", padding=(10, 10))
    usr_frame.grid(row=0, column=2, sticky='ew', padx=10, pady=10)
    lbl = ttk.Label(usr_frame, text=user[0][1].replace(' ', '\n'))
    lbl.pack(expand=True)

    if user[0][0] == 'Администратор':
        btn_import = ttk.Button(tab, text='Импорт заказов', command=lambda: db_command.add_order(tree))
        btn_import.grid(row=1, column=2, sticky='n', padx=10, pady=10)
        btn_add = ttk.Button(tab, text='Добавить заказ',
                             command=lambda: order_add_edit(tree, ('add',),
                                                              btn_import, btn_add, btn_edit, btn_del))
        btn_add.grid(row=2, column=2, sticky='n', padx=10, pady=10)
        btn_edit = ttk.Button(tab, text='Изменить заказ',
                              command=lambda: order_add_edit(tree, select_order,
                                                               btn_import, btn_add, btn_edit, btn_del))
        btn_edit.grid(row=3, column=2, sticky='n', padx=10, pady=10)
        btn_del = ttk.Button(tab, text='Удалить заказ',
                             command=lambda: delete_row(tree, table, select_order[0], 'заказ'))
        btn_del.grid(row=4, column=2, sticky='n', padx=10, pady=10)


def order_add_edit(tree, data, btn_import, btn_add, btn_edit, btn_del):
    # делаем кнопки добавления и изменения не активными
    btn_import.config(state='disabled')
    btn_add.config(state='disabled')
    btn_edit.config(state='disabled')
    btn_del.config(state='disabled')

    def on_child_close():
        # возвращаем нормальное состояние кнопок после закрытия окна
        btn_import.config(state='normal')
        btn_add.config(state='normal')
        btn_edit.config(state='normal')
        btn_del.config(state='normal')
        child.destroy()

    def data_save():
        upload = ([p.get() for p in input_row_list],)
        db_command.add_order(tree, add_edit=upload)
        on_child_close()

    child = Toplevel(bg='#FFFFFF')
    child.title('Карточка заказа')
    child.geometry('450x410')
    child.resizable(False, False)
    # действие при закрытии окна крестиком
    child.protocol("WM_DELETE_WINDOW", on_child_close)

    # Список для Label
    head = ['Номер заказа', 'Артикул', 'Дата заказа', 'Дата доставки',
            'Адрес пункта выдачи', 'ФИО клиента', 'Код для получения', 'Статус заказа']
    # пустой список для объектов ввода - Entry
    input_row_list = []
    for row in range(len(head)):
        ttk.Label(child, text=F"{head[row]}:").grid(row=row, column=0, sticky='w')
        input_row = ttk.Entry(child)
        input_row.grid(row=row, column=1, columnspan=2)
        input_row_list.append(input_row)  # добавляем строку ввода в список

    if data[0] == 'add':  # если мы хотим добавить товар
        pass  # ничего не делаем
    elif data[0] is None:  # если мы не выбрали товар для изменения
        pass  # ничего не делаем
    else:  # если мы хотим изменить выбранный товар
        for i in zip(input_row_list, data):  # перебираем сразу оба списка
            i[0].insert(0, i[1])  # заполняем поля данными из выбранной строки

    # кнопки сохранить и отмена
    btn_save = ttk.Button(child, text='Сохранить', command=data_save)
    btn_save.grid(row=8, column=1, padx=10, pady=10)
    btn_undo = ttk.Button(child, text='Отмена', command=on_child_close)
    btn_undo.grid(row=8, column=2, padx=10, pady=10)

    return child


# ПУНКТЫ ВЫДАЧИ
def points(tab, user):
    tab.rowconfigure(1, weight=1)

    columns = ('id', 'address')
    tree = ttk.Treeview(tab, columns=columns, show="headings")
    tree.grid(row=0, column=0, rowspan=2, sticky='ns')

    tree.heading('id', text="Номер ПВ")
    tree.heading('address', text="Адрес пункта выдачи")

    tree.column("#1", stretch=NO, width=100)
    tree.column("#2", stretch=NO, width=1100)

    # Вывод данных из БД
    tree.delete(*tree.get_children())  # Очистить таблицу
    for data in db_command.get_table('points'):
        tree.insert("", 'end', values=data)

    # добавляем вертикальную прокрутку
    scrollbar = ttk.Scrollbar(tab, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.grid(row=0, column=1, rowspan=2, sticky="ns")

    usr_frame = ttk.LabelFrame(tab, text="Пользователь", padding=(10, 10))
    usr_frame.grid(row=0, column=2, sticky='ew', padx=10, pady=10)
    lbl = ttk.Label(usr_frame, text=user[0][1].replace(' ', '\n'))
    lbl.pack(expand=True)

    if user[0][0] == 'Администратор':
        btn = ttk.Button(tab, text='Импорт пунктов выдачи', command=lambda: db_command.add_point(tree))
        btn.grid(row=1, column=2, sticky='n', padx=10, pady=10)


# ПОЛЬЗОВАТЕЛИ
def users(tab, user):
    tab.rowconfigure(1, weight=1)

    columns = ('role', 'fio', 'login', 'password')
    tree = ttk.Treeview(tab, columns=columns, show="headings")
    tree.grid(row=0, column=0, rowspan=2, sticky='ns')

    tree.heading('role', text="Роль сотрудника")
    tree.heading('fio', text="ФИО")
    tree.heading('login', text="Логин")
    tree.heading('password', text="Пароль")

    tree.column("#1", stretch=NO, width=310)
    tree.column("#2", stretch=NO, width=450)
    tree.column("#3", stretch=NO, width=285)
    tree.column("#4", stretch=NO, width=155)

    # Вывод данных из БД
    tree.delete(*tree.get_children())  # Очистить таблицу
    for data in db_command.get_table('users'):
        tree.insert("", 'end', values=data)

    # добавляем вертикальную прокрутку
    scrollbar = ttk.Scrollbar(tab, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.grid(row=0, column=1, rowspan=2, sticky="ns")

    usr_frame = ttk.LabelFrame(tab, text="Пользователь", padding=(10, 10))
    usr_frame.grid(row=0, column=2, sticky='ew', padx=10, pady=10)
    lbl = ttk.Label(usr_frame, text=user[0][1].replace(' ', '\n'))
    lbl.pack(expand=True)

    btn = ttk.Button(tab, text='Импорт пользователей', command=lambda: db_command.add_user(tree))
    btn.grid(row=1, column=2, sticky='n', padx=10, pady=10)


def main():
    window_entry().mainloop()


if __name__ == '__main__':
    db_create_table.create_table()
    main()
