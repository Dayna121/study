#5.8
print(5.8)
names = ["admin", 'gugi', 'Kate', 'Jimin', 'Liam']
for name in names:
    print(f"Hello,{name} would you like to see a stars report?")
#5.9
print(5.9)
names = ['']
for name in names:
    if names == '':
        print('cool')
    else:
        print("We need to ind some users!")
#5.10
print('5.10')
current_users = ['Liam', 'Leon', 'Simon', 'Robin', 'Mike']
new_users = ['Liam', 'Leon', 'Bear', 'Agust', 'Zack']
for users in new_users:
    for user in current_users:
        if users == user:
            # stroka = f"the {users}, {user} already exists, please choose another name"
            # print(stroka)
            print(user and users, "already exists, please choose another name")
#5.11
#6.1
print('6.1')
person = {'first_name': 'Kate', 'last_name': '?', 'age': '32', 'city': 'Shelkovo'}
for per in person:
    print(per, person[per])
