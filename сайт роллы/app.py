from flask import Flask, request, render_template, make_response, session, redirect, url_for
import sqlite3 as sql
import base64
import hashlib
from itertools import groupby

app = Flask(__name__)
app.secret_key = "TheSecretKey"
user = ""  # переменная для отслеживания пользователя
user_image = None  # картинка клиента или админа
rights = None  # права доступа для пользователя
name_cookie = "user"  # имя куки файла для авторизации


# запрос к базе данных для записи или проверки логина/пароля
# получаем логин, пароль, строка запроса к БД
def database_query(query, sql_write, username="", password="", access=None):
    global rights

    sha256 = hashlib.sha256()  # задаём алгоритм хеширования пароля
    sha256.update(password.encode())  # переводим пароль в двоичный вид
    password_hash = sha256.hexdigest()  # хешируем данные и возвращаем данные в шестнадцатеричном формате

    db = sql.connect('content/login_password.db')
    cursor = db.cursor()
    try:
        if query == "add":  # ДОБАВЛЕНИЕ ПОЛЬЗОВАТЕЛЯ
            cursor.execute(sql_write, (username, password_hash, access))
        elif query == "verify":  # ВЕРИФИКАЦИЯ ПОЛЬЗОВАТЕЛЯ
            cursor.execute(sql_write)  # запрашиваем хеш пароля по указанному логину
            data = cursor.fetchall()  # список кортежей
            if password_hash == data[0][0]:  # если хеш введённого пароля равен хешу пароля в БД, ТО...
                rights = data[0][1]  # ...сохраняем права доступа
            else:
                raise ValueError('Пароли не верны!')  # ...генерируем ошибку данных
            #raise - команда которая позволяет вернуть ошибку
        elif query == "cookie":  # проверка данных куки
            cursor.execute(sql_write)  # запрашиваем права пользователя по его логину
            acs = cursor.fetchall()  # список кортежей
            # если длина кортежа < 1, ТО...
            if len(acs) < 1:
                raise ValueError('Пользователь не найден!')  # ...генерируем ошибку данных
    # except Exception as e:
    #     print(e)
    except:
        return False
    else:
        return True
    finally:
        db.commit()
        db.close()


@app.route('/', methods=['GET', 'POST'])
def index():
    db = sql.connect('content/database.db')
    cursor = db.cursor()

    cursor.execute('''SELECT Категории.Категория,
                                 Товары.Код,
                                 Товары.Название,
                                 Товары.Состав,
                                 Товары.Вес,
                                 Товары.Цена,
                                 Товары.Изображение
                          FROM Категории, Товары
                          WHERE Товары.Категория_Код = Категории.Код''')
    data = cursor.fetchall()

    db.close()

    # заменяем двоичную кодировку картинки на кодировку base64
    for i in range(len(data)):
        temp_list = list(data[i])  # преобразуем кортеж в список
        # преобразуем двоичный код картинки в base64 и заменяем данные
        temp_list[-1] = base64.b64encode(temp_list[-1]).decode('utf-8')
        data[i] = temp_list  # помещаем список обратно

    columns = 4  # количество колонок

    # ключевая функция сортировки
    keyfunc = lambda x: x[0]

    # группируем данные по значению (по категории), все товары из одной категории будут в одном списке
    products = [list(y) for x, y in groupby(data, key=keyfunc)]

    # группируем данные по строкам
    for i, var in enumerate(products):
        products[i] = [products[i][p:columns + p] for p in range(0, len(products[i]), columns)]


    # image_base64 = []
    # for i in data:
    #     # преобразуем двоичный код картинки в base64 и сохраняем его в списке
    #     image_base64.append(base64.b64encode(i[4]).decode('utf-8'))


    # # создаём список с индексами для выведения данных на сайте
    # columns = 4  # количество колонок
    # col_list = []  # список с индексами
    # len_data = len(data)  # длина массива из БД
    # n = 0  # переменная для начала отсчёта индексов новой строки
    # for i in range(len_data // columns):  # получаем количество полных строк
    #     # создаём вложенный список с индексами, он будет строкой
    #     col_list.append([ind for ind in range(n, (i+1) * columns)])
    #     n = (i+1) * columns  # задаём начало отсчёта для списка из индексов новой строки
    # if len_data % columns != 0:  # если есть остаток, ТО
    #     # ...создаём вложенный список не полной строки
    #     col_list.append([ind for ind in range(n, len_data)])
    return render_template('index.html', rolls=products)

@app.route('/index/<m>/<name>/<price>')
def cart(m, name,price):
    if request.cookies.get(name_cookie) and request.cookies.get(name_cookie).split()[1] == 'client':
        buy = request.cookies.get(name_cookie).split()[0]
        if not session.get(buy) and m == '+': #если клиент еще не совершил покупки
            session[buy] = {} #пустая корзина
            session[buy][name] = [1, int(price)]
            session.modified = True
        elif not session[buy].get(name) and m == '+': #если товара нет в корзине
            session[buy][name] = [1,  int(price)]
            session.modified = True
        else:
            if m == '+':
                session[buy][name][0] += 1 #увел кол во на 1
                session[buy][name][1] +=  int(price)  # увел сумма
                session.modified = True
            elif m == '-':
                session[buy][name][0] -= 1  # уменш кол во на 1
                session[buy][name][1] -=  int(price)  # увел сумма
                session.modified = True
                if session[buy][name][0] == 0:
                    del session[buy][name] # удалить товар
                    session.modified = True
    print(session)

    return redirect(url_for('index'))



@app.route('/registration', methods=['GET', 'POST'])
def registration():
    global user, user_image
    invalid = None  # дополнительной информации
    access = ""  # права пользователя

    # проверяем кто перешёл по ссылке регистрации
    if user == "Администратор":
        user_image = "admin.jpg"
        access = "admin"
    elif user == "Клиент":
        user_image = "client.jpg"
        access = "client"

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # проверяем наличие недопустимых знаков
        if " " in username or " " in password:
            invalid = "Логин и/или пароль содержит недопустимые знаки"
        elif database_query('add',
                            F"INSERT INTO users (login, password, access) VALUES (?, ?, ?)",
                            username, password, access):
            return render_template('success.html')
        else:
            invalid = (0, "Данный логин уже занят")

    return render_template('registration.html', user=user, image=user_image, info=invalid)


@app.route('/admin', methods=['GET', 'POST'])
def admin():
    global user, user_image
    info = None  # переменная для отображения дополнительной информации

    user = "Администратор"
    user_image = "admin.jpg"

    # проверка прав пользователя, проверка наличия куки, пользователь есть в БД, ТО...
    if request.cookies.get(name_cookie) and 'admin' == request.cookies.get(name_cookie).split()[1] \
            and database_query('cookie',
                               F"SELECT access FROM users WHERE login = {request.cookies.get(name_cookie).split()[0]}"):
        return render_template('admin.html')  # открываем страницу
    elif request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if database_query('verify',
                          F"SELECT password, access FROM users WHERE login = {username} and access = 'admin'",
                          username,
                          password):
            create_cookie = make_response(render_template('admin.html'))
            # создаём cookie с именем user и данными в них 'логин/права', а также сроком действия 30 дней (в секундах)
            create_cookie.set_cookie(name_cookie, f'{username} {rights}', max_age=60 * 60 * 24 * 30)
            return create_cookie
        else:
            info = (1, "Логин и/или пароль введены не верно!")

    return render_template('login.html', user=user, image=user_image, info=info)


@app.route('/client', methods=['GET', 'POST'])
def client():
    global user, user_image
    info = None  # переменная для отображения дополнительной информации

    user = "Клиент"
    user_image = "client.jpg"
    name = request.cookies.get(name_cookie)
    if not session.get(name.split()[0]):
        cart = []
    else:
        cart = session[name.split()[0]]

    # проверка прав пользователя, проверка наличия куки, пользователь есть в БД, ТО...
    if name and 'client' == name.split()[1] \
            and database_query('cookie',
                               F"SELECT access FROM users WHERE login = {name.split()[0]}"):
        return render_template('client.html', cart=cart)  # открываем страницу
    elif request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if database_query('verify',
                          F"SELECT password, access FROM users WHERE login = {username} and access = 'client'",
                          username,
                          password):
            create_cookie = make_response(render_template('client.html', cart=cart))
            # создаём cookie с именем user и данными в них 'логин/права', а также сроком действия 30 дней (в секундах)
            create_cookie.set_cookie(name_cookie, f'{username} {rights}', max_age=60 * 60 * 24 * 30)
            return create_cookie
        else:
            info = (1, "Логин и/или пароль введены не верно!")

    return render_template('login.html', user=user, image=user_image, info=info)

@app.route('/client/del')
def delete():
    session.clear()
    return redirect(url_for('client'))
@app.route('/exit')
def exit():
    create_cookie = make_response(redirect(url_for('index')))
    create_cookie.delete_cookie(name_cookie)
    return create_cookie

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run()
