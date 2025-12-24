# dict = {"name":"Muhammed\n",
#         "surname":"Kartanbaev\n",
#         "age":17,
#         "country":"kyrgyzstan\n",
#         "region":"chui\n",
#         "city":"bishkek\n",
#         "address":"molodaya gvardiya\n"}
# print(dict["surname"], dict["name"], dict["age"], dict["country"], dict["region"], dict["city"], dict["address"])
from __phello__.ham import eggs

# dict = {"name":"nurbek",
#         "surname":"ulanov",
#         "age":30,
#         "address":"kokjar"}
# a = 0
# for i in range(3):
#     b = input("Enter a name: ")
#     c = input("Enter a surname: ")
#     d = input("Enter a age: ")
#     e = input("Enter a address: ")
#     if dict["name"] and c == dict["surname"] and d == dict["age"] and e == dict["address"]:
#         print("you guessed")
#         break
#     else:
#         print("try again")

# dict = {"name": "nurbek",
#         "surname": "ulanov",
#         "age": 30,
#         "address": "kokjar"}
# for i in range(3):
#     b = input("Enter a name: ")
#     c = input("Enter a surname: ")
#     d = int(input("Enter an age: "))
#     e = input("Enter an address: ")
#     if b == dict["name"] and c == dict["surname"] and d == dict["age"] and e == dict["address"]:
#         print("You guessed")
#         break
#     else:
#         print("Try again")

# book = {"muhammed": "12345", "dastan": "67890"}
# for i in range(5):
#     print("1:find")
#     print("2:add")
#     print("3:delete")
#     print("4:exit")
#     c = input("Choose: ")
#     if c == "1":
#         n = input("Enter name: ")
#         elif book[n]:
#             print("Phone number:", book[n])
#         else:
#             print("Contact not found.")
#     elif c == "2":
#         name = input("Enter new name: ")
#         num = input("Enter phone number: ")
#         book[name] = num
#         print("Contact added.")
#         for k in book:
#             print(k, ":", book[k])
#         break
#     elif c == "3":
#         n = input("Enter name to delete: ")
#         if n in book:
#             del book[n]
#             print("Contact deleted.")
#             for k in book:
#                 print(k, ":", book[k])
#         else:
#             print("Contact not found.")
#     elif c == "4":
#         print("Program finished.")
#         break
#     else:
#         print("Invalid option.")


# dict = {"muhammed": "12345", "dastan": "67890"}
# for i in range(5):
#     print("1:find")
#     print("2:add")
#     print("3:delete")
#     print("4:exit")
#     a = input("choose a option:")
#     if a == "1":
#         print()


# задание 1
#
# сделать программу переводчик слов
# первый пукт спросить у пользователя чтобы получить
#  перевод именно от русского на английский надо ввести 1 это пункт
#  где пользователь введет слово и после надо проказать перевод этого слова
#  если оно состоит в словаре тогда надо показать перевод его
#  если нет тогда 2 пункт надо чтоделать так чтобы пользователь введет
#  новое слово и перевод добавит в словарь
#  и после показать успешное добавление нового слово
#  и после заверщение работы 3 пунктэ

# dictionary = {
#     "Привет": "Hello",
#     "Мир": "World",
#     "Кот": "Cat",
#     "Собака": "Dog"}
# print("welcome to translator")
# print("to translate , select 1:")
# choice = input("your choice: ")
# if choice == "1":
#     word = input("enter a words to translate: ")
# elif word in dictionary:
#     print("translate:", dictionary[word])
#     else:
#         print("no word found.")
#         dictionary[word] = input("enter word to translation " + word + ": ")
#         print("word", word, "successfully added")
# print("thank you for choosing us")
#
# dict = {
#     "monday": 22,
#     "tuesday": 23,
#     "wednesday": 24,
#     "thursday": 25,
#     "friday": 26}
# while True:
#     print("menu")
#     print("1 - show weather")
#     print("2 - add day and temperature")
#     print("3 - change temperature")
#     print("4 - hottest day")
#     print("5 - exit")
#     a = input("select option 1-5:")
#     if a == "1":
#         print("monday -", dict["monday"], "°C")
#         print("tuesday -", dict["tuesday"], "°C")
#         print("wednesday -", dict["wednesday"], "°C")
#         print("thursday -", dict["thursday"], "°C")
#         print("friday -", dict["friday"], "°C")
#     elif a == "2":
#         b = input("add day: ")
#         c = int(input("add temperature: "))
#         dict[b] = c
#         print("added successfully!")
#     elif a == "3":
#         d = input("change day: ")
#         e = int(input("new temperature: "))
#         dict[d] = e
#         print("changed successfully!")
#     elif a == "4":
#         print("hottest day - friday 26°C")
#     elif a == "5":
#         print("exit successfully!")
#         break
#     else:
#         print("Error: invalid input!")


# dict = {
#     "monday": 22,
#     "tuesday": 23,
#     "wednesday": 24,
#     "thursday": 25,
#     "friday": 26}
# while True:
#     print("menu")
#     print("1 - show weather")
#     print("2 - add day and temperature")
#     print("3 - change temperature")
#     print("4 - hottest day")
#     print("5 - exit")
#     a = input("select option 1-5:")
#     if a == "1":
#         print("monday -", dict["monday"], "°C")
#         print("tuesday -", dict["tuesday"], "°C")
#         print("wednesday -", dict["wednesday"], "°C")
#         print("thursday -", dict["thursday"], "°C")
#         print("friday -", dict["friday"], "°C")
#     elif a == "2":
#         b = input("add day: ")
#         c = int(input("add temperature: "))
#         dict[b] = c
#         print("added successfully!")
#     else:
#         print("invalid input"))


# dict = {
#     "apple": 10,
#     "bread": 20,
#     "milk": 30,
#     "eggs": 50}
# c = []
# while True:
#     print(" MENU ")
#     print("1 - show products")
#     print("2 - add product to cart")
#     print("3 - remove product from cart")
#     print("4 - show cart")
#     print("5 - exit")
#     a = input("choose option: ")
#     if a == "1":
#         print("apple -", dict["apple"])
#         print("bread -", dict["bread"])
#         print("milk -", dict["milk"])
#         print("eggs -", dict["eggs"])
#     elif a == "2":
#         b = input("enter product: ")
#         q = input("enter quantity: ")
#         c[b] = q
#         print(b, "added to cart")
#     elif a == "3":
#         n = input("enter product to remove: ")
#         c[n] = "0"
#         print(n, "removed from cart")
#     elif a == "4":
#         print("Cart contents:")
#         print("apple -", c["apple"])
#         print("bread -", c["bread"])
#         print("milk -", c["milk"])
#         print("eggs -", c["eggs"])
#     elif a == "5":
#         print("exit")
#         break
#     else:
#         print("invalid choice")


# words = {}
# while True:
#     word = input("enter a word: ")
#     if word == "stop":
#         break
#     elif word in words:
#         words[word] += 1
#     else:
#         words[word] = 1
# keys = list(words.keys())
# i = 0
# while i < len(keys):
#     key = keys[i]
#     print(key, ":", words[key], "once")
#     i += 1



# задание
# создание электронный дневник
# в ней пользователь может  добавить учеников и их оценки
# изменить данные и смотреть средний балл каждого ученика
# первый пункт добавить ученика
# 2 пункт добавить оценку ученика
# 3 показать все оценки
# 4 показать балл ученика
# 5  выход
# доавбить имя ученика
# и после доабавление показать имя добавленного ученика и написать что данный ученик добавлен
# 2 пункт ввести имя ученика и дать ему оценку от 1 до 5
# и написать что оценка данному ученику добавлен
# при ошибке напистаь что такой оценки нет
# и еще если нет такого ученика написать что нет токого ученика
# 3 пункт список учеников и их оценки
# 4 пункт
# средний балл ученика если ученик больше 4 балла тогда отличник
# если меньше 4  написать что надо потянуть оценки
# при любой другой ситуации написать что нет данных данного ученика и не оценки
# 5 выход из программы  если и написать логику ошибка при выходе из программы должно быть написано
# ошибка выберите 1 от 5 действии в программе

# diary = {}
#
# while True:
#     print("---Teacher journal---")
#     print("1 - add children")
#     print("2 - add a grade")
#     print("3 - show students grades")
#     print("4 - show the student’s score")
#     print("5 - Exit")
#     choice = input("Enter your choice: ")
#     if choice == "1":
#         name = input("Enter student's name: ")
#         if name not in diary:
#             diary[name] = []
#             print("Student successfully added")
#         else:
#             print("This student already exists")
#     elif choice == "2":
#         name = input("Enter student's name: ")
#         if name in diary:
#             grade = input("Enter student's grade: ")
#             diary[name].append(grade)
#             print("Grade successfully added")
#         else:
#             print("No such student")
#     elif choice == "3":
#         if len(diary) == 0:
#             print("No students yet")
#         else:
#             print("All students and their grades:")
#             print(diary)
#     elif choice == "4":
#         name = input("Enter student's name: ")
#         if name in diary:
#             print("Grades of", name, ":", diary[name])
#         else:
#             print("No such student")
#     elif choice == "5":
#         print("Exit")
#         break
#     else:
#         print("Invalid choice")