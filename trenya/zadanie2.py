# slovar = {'key1' : [1, 2, 3, 4, 5]}
# data = slovar['key1']
# for sl in data:
#     print(sl)
slov1 = {'vendor' : {'apple' : 100, 'sony' : 200}}
for s in slov1:
    print(s)
    print('......')
    for z in slov1[s]:
        print(z, '=', slov1[s][z])


