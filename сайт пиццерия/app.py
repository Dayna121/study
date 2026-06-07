from flask import Flask, request, render_template, make_response, session, redirect, url_for
#рендер возвр страницу
import sqlite3 as sql
import base64
import hashlib #хэширование паролей
from flask_bootstrap import Bootstrap


#https://icons.getbootstrap.com/

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('base.html')








if __name__ == '__main__':
    app.run()
#простые шаблоны для сайта найти