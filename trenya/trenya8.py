getData = {'vendors' : [{'sony': {'sum':100, 'employers':1000}}, {'apple':{'sum':200, 'employers': 2000, 'minus':1500}}], 'itogo':3000}
# print(getData)

for key in getData:
    # print(key)
    # print('type(key)', type(key))
    # print(getData[key])
    # print('type(getData[key])', type(getData[key]))
    if isinstance(getData[key], list):
        print(key, '\n----------------') # vensors itogo
        for i in getData[key]:
            # print(i) # {sony: ...} {apple : ...}
            # print('i', type(i))
            for j in i:
                print(j) # sony apple
                    #print(i[j])
                if isinstance(i[j], dict):
                    for key2 in i[j]:
                        k2 = key2
                        print(k2, "=", i[j][key2])

    else:
        print('\n----------------\n', key, '=', getData[key]) # itogo

















