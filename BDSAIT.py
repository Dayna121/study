import sqlite3 as sql

db = sql.connect('database.db')
cursor = db.cursor()
#folder_dir = "C:Users\PycharmProjects\Project_sait\static\pic"
shushi = ["Макидзуси", "Хосомаки", "Футомаки", "Урамаки", "Нигири", "Тэмпура"]
pic = {"Макидзуси": "Makijgysi.png",  "Хосомаки": "Hosomaki.png","Футомаки": 'Phutomaki.png', "Урамаки": "Uramaki.png","Нигири": "Nigiri.png","Тэмпура": "Tempura.png"}
# cursor.execute('''CREATE TABLE IF NOT EXISTS SHUSHI(
#      "id INTEGER"
#     "sushi TEXT"
#      )
#      ''')
cursor.execute("CREATE TABLE IF NOT EXISTS sushi ("
                         "id INTEGER PRIMARY KEY AUTOINCREMENT,"
                         "category_name TEXT NOT NULL"
                         ")")




for s in shushi:
    cursor.execute('INSERT INTO sushi (category_name) VALUES (?)',(s,))
db.commit() #сохранение изменения
db.close()#(важно)!!!
