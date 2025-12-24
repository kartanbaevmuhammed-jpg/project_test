# list = ["яблоко", "груша","вишня", 21,4.6, True]
# print(list[-1])
# list.append("арбуз")# append командасы листке жаны маалымат кошуу
# list.clear() #  очистка данных в листе
# list.pop() # удаляет последний из списка

# list = ["apple" ,"pear" , "cherry" , 21 , 4.6 , True]
# # list.append("watermelon")
# # list.clear()
# # list.pop(0)
# print(list[0])
# print(list[1])
# print(list[2])

# list = ["bmw" , "mers" , "porsche" , "audi" ]
# for  i in list:
#     print(i)

# list = [5,4,6,2,9,4,8,2]
# for i in list:
#     if i % 2 == 0:
#         print(i , "even")
#     else:
#         print(i , "odd")

# lst = [1, 2, 3, 4, 5,6,7,8,9,-9,-8,-7,-6 -5, -4, -3, -2, -1]
# a = []
# b = []
# for i in lst:
#     if i > 0:
#         a.append(i)
#     else:
#         b.append(i)
# print("positive:", a)
# print("negative:", b)

# list = [12,43,64,84,23,54,34,98,78,84,47,45,29,11,44,22]
# b = []
# c = []
# i = 0
# while i < len(list):
#     if list[i] > 50:
#         b.append(list[i])
#     else:
#         c.append(list[i])
#     i += 1
# print("big numbers:", b)
# print("small numbers:", c)


# list = [12, 33, 54, 56, 43, 23, 54, 87, 78, 62, 39, 91, 63, 23, 29, 19, 37]
# big = list[0]
# small = list[0]
# for i in list:
#     if i > big:
#         big = i
#     else:
#         if i < small:
#             small = i
# print("big number:", big)
# print("small number:", small)

# list = ["muha","dastan","erbol"]
# for i in list:
#     if i == "muha":
#         print(len(list))


# a = "1234"
# b = 0
# while b < 3:
#     g = input("enter a password: ")
#     if a == g:
#         print("access allowed.")
#         break
#     else:
#         print("incorrect password.")
#         b = b + 1
# if b == 3:
#     print("access denied. attempts are over.")

# list = []
# c = 0
# for i in range(6):
#     b = int(input("Enter a number: "))
#     list.append(b)
#     if b > 10 and b <= 50:
#         print(b, "YES")
#         c += 1
#     else:
#         print(b, "NO")
# print("all entered numbers:", list)
# print("Number of values greater than 10 and less than or equal to 50:" , c)

# list = []
# a = 7
# for i in range(a):
#     b = int(input("Enter a number: "))
#     list.append(b)
#     if i > 0 and list[i] <= list[i - 1]:
#         print("try again")
#         break
#     else:
#         print("all numbers:")