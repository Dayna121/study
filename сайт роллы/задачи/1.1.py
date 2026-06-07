# # num = 5
# # print('0' * num)
# lst1 = [1, 2, 3, 4, 5]
# lst2 = [4, 5, 6, 7, 8]
# lst3 = []
# # for i in lst1:
# #     if i in lst2:
# #         lst3.append(i)
# # print(lst3)
# nums = [-1,2,3,4,5,-6,1,-9]
# N = 0
# for i in nums:
#     if i > 0:
#         N += 1
# print(N)
#Дан текст со словами.
#Запишите в список все слова, начинающиеся на букву 'a'.
# a = []
# text = ['Phaenonin Greek mythology is the sky god of the star of Cronus, as in the planet Saturn. The name Phaenon is sometimes used poetically to refer to the planet Saturn.However, unlike other ancient authors, who mention that Phaenon was the name of the star of Cronus']
# for t in text:
#     words = t.split()
#     #print(words)
#     for word in words:
#         if 'a' in word[0]:
#             print(word)
#             # w = word.split(',')
#             # print(w)
#             #a.append(word)
# #print(a)


# for num in range(1,101):
#     print(num)

# for num in range(-100,2):
#     print(num)


# nrevnum = []
# for num in range(1,101):
#     nrevnum.append(num)
# for n in reversed(nrevnum):
#     print(n)
# for num in range(100, 0, -1):
#     print(num)

# for num in range(1,101):
#     if not num % 2:print(num)
#
# -

#6
# spis = [1,2,3,4,5,6]
# print(spis[-2:])

# stroka = 'hejdkwwdw'
# spis = []
# for s in stroka:
#     spis.append(s)
# print(spis)

# sett = set(stroka)
# print(sett)

#5
# for num in range(1,101):
#     if not num % 3:print(num)
#////
a = 1
b = 2
def sum(a,b):
    return a + b
c = sum(a, b)
print(c)
