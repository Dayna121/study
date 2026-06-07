with open('C:\\Users\\User1\\Desktop\\alg\\vod.txt','r') as f:
    a = f.read()
razdel = a.split('\n')
zagolovok = razdel[0].split(';')

slovar = {}
category = 0
index = 0
proizvoditel = 0
cena = None
kolvo = 0
if category == "категория" :
    category = index
if proizvoditel == "производитель":
    proizvoditel =  index
if cena == "цена":
    cena = index
if kolvo == "количество":
    kolvo = index
