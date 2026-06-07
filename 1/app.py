#https://proglib.io/p/samouchitel-po-python-dlya-nachinayushchih-chast-23-osnovy-veb-razrabotki-na-flask-2023-06-27
from flask import Flask
from flask import render_template #request
from markupsafe import Markup

app = Flask(__name__)
#то что вводит пользователь
@app.route('/hello')
def hello():
    user_name = "Mihail"
    return render_template('hello.html', name=user_name)

# @app.route('/', methods=['GET', 'POST'])
# def guest():
#     user_name = "Гость"
#
#     if request.method == 'POST':
#         user_name = request.form['name']
#
#     return render_template('hello.html', name=user_name)


@app.route('/')
def home():
    # return "Это наш сайт"
    return render_template('hello.html') # добавили позднее

@app.route('/about') # можем пекрейти на страницу http://127.0.0.1:5000/about
def about():
    user_name = "Mihail"

    textPage = Markup('<ul><li>Пункт 1</li><li>Пункт 2</li></ul>')

    # return 'my page'
    return render_template('about.html', name=user_name, page=textPage)

@app.route('/contact')
def contact():
    return "Hello World"

if __name__ == "__main__":
    app.run(debug=True)
