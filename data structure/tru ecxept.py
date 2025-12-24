# try:
#     muha = int(input("Enter a age: "))
#     print("age: " , muha)
# except ValueError:
#     print("error, enter only a number")
#
# try:
#     muha = int(input("enter the first number: "))
#     atai = int(input("enter a second  number: "))
#     num1 = int(muha)
#     num2 = int(atai)
#     result = num1 / num2
#     print("result" , result)
# except ValueError:
#     print("Error: You need to enter only a number")
# except ZeroDivisionError:
#     print("Error: Division by zero is not possible")
#
# try:
#     muha = input("Enter the first number: ")
#     dastan = input("Enter an operation (+, -, *, /): ")
#     atai = input("Enter the second number: ")
#     num1 = int(muha)
#     num2 = int(atai)
#     if dastan == "+":
#         print("Result:", num1 + num2)
#     elif dastan == "-":
#         print("Result:", num1 - num2)
#     elif dastan == "*":
#         print("Result:", num1 * num2)
#     elif dastan == "/":
#         print("Result:", num1 / num2)
#     else:
#         print("Error: invalid operation!")
# except ValueError:
#     print("Error: you must enter numbers only!")
# except ZeroDivisionError:
#     print("Error: division by zero is not allowed!")
#
#
# try:
#     muha = input("Enter a age: ")
#     age = int(muha)
#     if age < 0:
#         print("Error: age cannot be negative!")
#     elif age >= 18:
#         print("Access granted")
#     else:
#         print("Access denied")
# except ValueError:
#     print("Error: you must enter a number!")


# muha = []
# atai = []
# try:
#     i = 0
#     while i < 10:
#         a = input("Enter a number: ")
#         muha.append(a)
#         b = int(a)
#         atai.append(b)
#         i += 1
# except:
#     "dastan"
# print("All numbers:", muha)
# print("Only numbers:", atai)

# muha = []
# while True:
#     print("1 — add item")
#     print("2 — remove item")
#     print("3 — show list")
#     print("4 — exit")
#     try:
#         atai = int(input("Choose: "))
#         if atai == 1:
#             dastan = input("Enter item: ")
#             muha.append(dastan)
#             print("Added\n")
#         elif atai == 2:
#             dastan = input("Enter item to remove: ")
#             muha.remove(dastan)
#             print("Removed\n")
#         elif atai == 3:
#             print("Your list:", muha, "\n")
#
#        elif atai == 4:
#             print("Goodbye")
#             break
#         else:
#             print("Wrong option\n")
#     except:
#         print("Error , Wrong input\n")


# atai = 0
# while True:
#     muha = input("Enter a number or 'stop' to exit: ")
#     if muha.lower() == "stop":
#         break
#     try:
#         number = int(muha)
#     except ValueError:
#         print("Error , that's not a number , Try again.")
#     else:
#         atai += number
# print("Sum of numbers:", atai)

# numbers = []
# print("Enter a number: ")
# while True:
#     muha = input("")
#     if muha == "":
#         break
#     try:
#         num = int(muha)
#         numbers.append(num)
#     except ValueError:
#         print("Invalid input , please try again")
#     numbers.sort()
#     print(numbers)-

# people = {"muha": 17,
#           "atai": 18,
#           "dastan":19,
#           "eldos":"???"}
# while True:
#     try:
#         name = input("Enter your name: ")
#         if name == "":
#             break
#         if name not in people:
#             print("error , name not found\n")
#         elif str(people[name]).isdigit():
#             print("age: " , people[name] , "\n")
#         else:
#             print("error , age is not a number \n")
#     except ValueError:
#         print("input error , please try again\n")


