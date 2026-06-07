#pip install Pillow
from tkinter import *
from tkinter import ttk
#from tkinter import PhotoImage
from PIL import Image, ImageTk
#import tk_excel


def enter():
    root2 = Tk()

    #root.destroy()
    root2.geometry("900x900")
    root2.title("Главное окно")
    button_return = ttk.Button(root2,text="Назад")
    button_return.place(x=800, y=30)



def main():
    #Окно_входа
    root = Tk()
    root.resizable(False, False)
    root.title('Вход в систему')
    root.geometry("600x300")
    root.grid_columnconfigure(0, weight=1)
    photo_icon = PhotoImage(file='icon.png')
    root.iconphoto(False, photo_icon)
    #Картинка
    photo = ImageTk.PhotoImage(Image.open("images/G1.png").resize((50, 50)))
    image_label = ttk.Label(root, image=photo)
    image_label.pack()
    #Текст
    label1 = ttk.Label(root, text='ООО Обувь')
    label1.place(relx=0.5, rely=0.2, anchor='center')
    #Логин_пароль_тест
    label_login = ttk.Label(root, text='Логин:')
    label_login.place(relx=0.3, rely=0.3, anchor='w')
    password_login = ttk.Label(root, text='Пароль:')
    password_login.place(relx=0.3,x=-8, rely=0.4, anchor='w')
    #Логин_пароль_ввод
    login_enter = ttk.Entry(root)
    login_enter.place(relx=0.5, rely=0.3, anchor='center', width=150)
    password_enter2 = ttk.Entry(root)
    password_enter2.place(relx=0.5, rely=0.4, anchor='center', width=150)
    #Кнопки
    btn1 = ttk.Button(text="Вход", command=enter())
    btn1.place(relx=0.5,x=35, rely=0.5, anchor='center')
    btn2 = ttk.Button(text="Гость")
    btn2.place(relx=0.4, rely=0.5, anchor='center')
    root.mainloop()

main()
