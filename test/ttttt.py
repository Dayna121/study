from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk





def main():
    root = Tk()
    root.resizable(False, False)
    root.title('Вход в систему')
    root.geometry("600x300")
    root.grid_columnconfigure(0, weight=1)

    # Иконка окна (если файл существует)
    try:
        photo_icon = PhotoImage(file='icon.png')
        root.iconphoto(False, photo_icon)
    except:
        pass

    # Картинка
    try:
        photo = ImageTk.PhotoImage(Image.open("images/G1.png").resize((50, 50)))
        image_label = ttk.Label(root, image=photo)
        image_label.image = photo  # сохраняем ссылку
        image_label.pack()
    except:
        pass

    # Текст
    label1 = ttk.Label(root, text='ООО Обувь')
    label1.place(relx=0.5, rely=0.2, anchor='center')

    # Логин и пароль
    label_login = ttk.Label(root, text='Логин:')
    label_login.place(relx=0.3, rely=0.3, anchor='w')
    password_login = ttk.Label(root, text='Пароль:')
    password_login.place(relx=0.3, x=-8, rely=0.4, anchor='w')

    login_enter = ttk.Entry(root)
    login_enter.place(relx=0.5, rely=0.3, anchor='center', width=150)
    password_enter2 = ttk.Entry(root)
    password_enter2.place(relx=0.5, rely=0.4, anchor='center', width=150)

    # Функция для открытия второго окна (главного)
    def enter():
        # Скрываем окно входа
        root.withdraw()

        # Создаём новое окно
        root2 = Toplevel(root)
        root2.resizable(False, False)
        root2.geometry("900x900")
        root2.title("Главное окно")
        root2.protocol("WM_DELETE_WINDOW", lambda: on_close(root2, root))  # обработка крестика

        # Кнопка "Назад" – закрывает root2 и показывает root
        button_return = ttk.Button(root2, text="Назад", command=lambda: go_back(root2, root))
        button_return.place(x=800, y=30)

        # таблица
        columns = ()
        table = ttk.Treeview(root2,columns=columns,show="headings")
        table.pack(fill=BOTH,  expand=0, pady=80)

    # Функция возврата
    def go_back(second_window, main_window):
        second_window.destroy()
        main_window.deiconify()  # показываем главное окно

    # Функция для закрытия второго окна через крестик
    def on_close(second_window, main_window):
        second_window.destroy()
        main_window.deiconify()
        main_window.quit()  # если нужно завершить приложение, когда закрыто последнее окно

    # Кнопки
    btn1 = ttk.Button(root, text="Вход", command=enter)  # без скобок
    btn1.place(relx=0.5, x=35, rely=0.5, anchor='center')

    btn2 = ttk.Button(root, text="Гость")
    btn2.place(relx=0.4, rely=0.5, anchor='center')

    root.mainloop()

if __name__ == "__main__":
    main()