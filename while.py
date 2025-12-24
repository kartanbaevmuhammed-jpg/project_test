####  tems while ####
"""
while это цикл в пайтоне
 """
a = int(input("enter a number: "))
b = 1
while b<=a:
  print(b)
    b=b+1
#
# a = int(input("enter a number"))
# while a>0:
#     print(a)
#     a -= 1
# print("start")
#
# # x = 0
# while x < 7 or x > 7:
#     x = int(input("guess the number: "))
#     if x < 7:
#         print("less than 7")
#     else:
#         if x > 7:
#             print("more than 7")
# print("you guessed")

# a = int(input("enter a multiplication number: "))
# b = 1
# while b <= 10:
#     print(a, "*" , b , "=" , a*b )
#     b=b+1

# a = 7
# b = "flash"
# c = 0
# x = 0
# y = ""
# while x != a or y != b:
#     x = int(input("enter a number: "))
#     y = input("enter a name: ")
#     c = c + 1
# print("you guessed")
# print("attempts:" , c)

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

# a = int(input("enter a number (0 to exit): "))
# while a != 0:
#     print("you number a:", a)
#     b = int(input("enter a number (0 to exit): "))
#     if b == 0:
#         print("you number b:", b)
#         break
# print("cycle is complete")

# b = 1000
# while True:
#     print(" Выберите операцию:")
#     print("1 - Посмотреть баланс")
#     print("2 - Пополнить баланс")
#     print("3 - Снять со счёта")
#     print("4 - Выход из банкомата")
#     c = int(input("Введите номер операции: "))
#     if c == 1:
#         print("Ваш текущий баланс:", b, "coм")
#     elif c == 2:
#         s = int(input("Введите сумму для пополнения: "))
#         if s > 0:
#             b += s
#             print("Баланс успешно пополнен. Текущий баланс:", b, "сом")
#         else:
#             print("Введите положительное число!")
#     elif c == 3:
#         s = int(input("Введите сумму для снятия: "))
#         if s > 0:
#             if s <= b:
#                 b -= s
#                 print("Снято", s, "сом. Остаток на счёте:", b, "сом")
#             else:
#                 print("Недостаточно средств на счёте!")
#         else:
#             print("Введите положительное число!")
#     elif c == 4:
#         print("Спасибо, что воспользовались банкоматом!")
#         break
#     else:
#         print("Неверный ввод. Пожалуйста, выберите операцию из списка.")

# b = "1234"
# c = 0
# while c < 3:
#     a = input("enter a password: ")
#     if a == b:
#         print("access allowed.")
#         break
#     else:
#         print("incorrect password.")
#         c = c + 1
# if c == 3:
#     print("access denied. attempts are over.")