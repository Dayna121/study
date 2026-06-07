slov = {'vendor': {'apple': 100, 'sony': 200}}
newslov = {}
def copyslov(slov):
    for s in slov:
        newslov[s] = slov[s]

    return newslov

copyslov(slov)
slov2 = copyslov(slov)
h = newslov
print('slov', slov)
print('slov2', slov2)
print(h)