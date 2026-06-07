#https://proglib.io/p/samouchitel-po-python-dlya-nachinayushchih-chast-23-osnovy-veb-razrabotki-na-flask-2023-06-27
from flask import Flask, render_template, request
import sqlite3
import os
# app.config["UPLOAD_FOLDER"]  = os.path.join("static", "pic")
# PATH = os.path.join("static", "pic")
# print(app.c)
app = Flask(__name__)

DBNAME = 'database.db'

@app.route('/', methods=['GET', 'POST'])
# def guest():
#     user_name = "Гость"
#
#     user_name = "Mihail"
#     imageUr = "Hosomaki.png"
#     imageUrl = "Makijgysi.png"
#
#     if request.method == 'POST': # с формы поля ввода
#         user_name = request.form['name']
#
#     return render_template('hello.html', name=user_name, imageUrl=imageUrl, imageUr=imageUr)


# @app.route('/') # главная страница
# def home():
#     # return "Это наш сайт"
#     return render_template('index.html') # добавили позднее


@app.route('/adminsait')
def admin():
    # cur.execute('SELECT * FROM database.db')
    # # # fetchall() – возвращает число записей в виде упорядоченного списка;
    # rows = cur.fetchall()
    connection = sqlite3.connect(DBNAME)

    # создание объекта курсора для перемещения по БД
    cursor = connection.cursor()

    # -----------
    # РАБОТА С БД
    # -----------

    # запрос БД

    # запуск запроса
    cursor.execute("SELECT * FROM sushi")

    # выборка данных из курсора
    data = cursor.fetchall()

    print(data)

    return render_template('adminsait.html', data=data)

@app.route('/tovars')
def tovars():
    return render_template('tovars.html')

@app.route('/sushi1')
def sushi1():
    return render_template('sushi1.html')


app.run()
