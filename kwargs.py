# ### kwargs ####
# def ai(**kwargs):
#     print("your list - " , kwargs)
#
# ai(name='John', age=20)
#
# def ai (*args, **kwargs):
#     print("your list - ", args , kwargs)
#
# ai( "hello" , name='John', age=20)
#
# def ai(*args,**kwargs):
#     for arg in range(1):
#         print("you name: ",kwargs["name"])
#         print("your surname: ",kwargs["surname"])
#         print("your age: ",kwargs["age"])
#         print("your apartment number: " , args[0])
#         print("your city of residence: ", args[1])
#
# ai(46,"bishkek",name="muhammed", surname="kartanbaev" , age=17)
#
# def ai(*args,**kwargs):
#     while True:
#         print("you name: ",kwargs["name"])
#         print("your surname: ",kwargs["surname"])
#         print("your age: ",kwargs["age"])
#         print("your apartment number: " , args[0])
#         print("your city of residence: ", args[1])
#         break
#
# ai(46 , "bishkek" , name="muhammed", surname="kartanbaev", age=17)
#
# def anketa(**kwargs):
#     age = kwargs.get('age')
#     if age < 18:
#         print("Access denied: " "\nYou are under eighteen: ")
#     else:
#         print("Welcome to!")
#
# anketa(age=17, name="muhammed" , surname="kartanbaev" , city="bishkek")
# Задание 1. Приветствие
# Цель: научиться использовать *args и **kwargs вместе.
# Условие:
# Создай функцию greet(*args, **kwargs), которая:
# принимает любое количество имён через *args;
# принимает параметр greeting через **kwargs;
# выводит приветствие для каждого имени
#
# def greet(*args, **kwargs):
#     greeting = kwargs.get("greeting", "Hello")
#     for name in args:
#         print(f"{greeting}-{name}")
#
# greet("MUHAMMED" , "ATAI" , "DASTAN")
#
# def purchase(*args, **kwargs):
#     price = 250
#     quantity = len(args)
#     total = quantity * price
#     name = kwargs.get("name", "Unknown customer")
#     city = kwargs.get("city", "Unknown city")
#     print("--- RECEIPT ---")
#     print(f"Customer: {name}")
#     print(f"City: {city}")
#     print(f"Number of items: {quantity}")
#     print(f"Total amount: {total} som")
#
# purchase("socks", name="Muhammed", city="Bishkek")
#
# def delivery(*args, **kwargs):
#     print("--CHECK--")
#     for atai in args:
#         print("Your dishes -", atai)
#     print("customer name: " , kwargs.get("name"))
#     print("customer address: " , kwargs.get("address"))
#     print("total dishes: " , len(args))
#
# delivery("Pizza", "Sushi", "Burger" , name="Muhammed" , address="frunze 74")
#
#
# def calculator(*args, **kwargs):
#     operation = kwargs['operation']
#     if operation == 'add':
#         return sum(args)
#     elif operation == 'sub':
#         res = args[0]
#         for num in args[1:]:
#             res -= num
#         return res
#     elif operation == 'mul':
#         res = 1
#         for num in args:
#             res *= num
#         return res
#     elif operation == 'div':
#         res = args[0]
#         for num in args[1:]:
#             res /= num
#         return res
#     else:
#         return 'Error: unknown operation'
#
# print("RESULT - " , calculator(2, 3, 4, operation='add'))
# print("RESULT - " , calculator(10, 3, 2, operation='sub'))
# print("RESULT - " , calculator(2, 3, 4, operation='mul'))
# print("RESULT - " , calculator(100, 2, 5, operation='div'))
# print("GOODBYE!!!")
#
# def average_filter(*args , **kwargs):
#     numbers = list(args) + list(kwargs.values())
#     print(sum(numbers) / len(numbers))
#
# average_filter(0,1,2,3,4,5,6,7,8,9)
