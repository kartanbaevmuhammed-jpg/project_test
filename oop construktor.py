# class Car:
#     #  поля в классе
#     model = "BMW"
#     age = 2024
#     color = "black"
#     country = "Germany"
#     # методы в классе
#     def start(self):
#         return "стартуй заводи матор"
#     def move(self):
#         return "начать движение"
#     def stop(self):
#         return "стоп на месте и выключи двигатель"
#
# car = Car()
# print(car.start())
# print(car.move())
# print(car.stop())
#

# class Book:
#     title = "Harry Potter"
#     author = "J.K. Rowling"
#     year = 1997 - 2007
#     genre = "Fantasy"
#     def details(self):
#         print("Title:", self.title)
#         print("Author:", self.author)
#         print("Year:", self.year)
#         print("Genre:", self.genre)
#     def short(self):
#         print("Title:", self.title)
#         print("Author:", self.author)
#     def year_info(self):
#         print("Year of Publication:", self.year)
# book = Book()
# book.details()
# book.short()
# book.year_info()

# class Restaurant:
#     name = "Фрунзе"
#     cuisine = "Русская"
#     rating = 4.8
#     address = "г. Бишкек, ул. Фрунзе, 123"
#     opening_hours = "09:00 AM - 11:00 PM"
#     def basic(self):
#         print("Restaurant Name:", self.name)
#         print("Cuisine:", self.cuisine)
#     def rating_info(self):
#         print("Rating:", self.rating, "stars")
#     def location(self):
#         print("Address:", self.address)
#     def hours(self):
#         print("Opening Hours:", self.opening_hours)
# restaurant = Restaurant()
# restaurant.basic()
# restaurant.rating_info()
# restaurant.location()
# restaurant.hours()

# class Restaurant:
#     name = "Frunze"
#     cuisine = "Russian"
#     rating = 4.8
#     address = "G.Bishkek , Ul. Frunze, 123"
#     opening_hours = "09:00 am - 11:00 pm"
#     def basic(self):
#         print("Restaurant name:" , self.name)
#         print("cuisine:" , self.cuisine)
#     def rating_info(self):
#         print("Rating:" , self.rating  , "stars")
#     def location(self):
#         print("Address:" , self.address)
#     def hours(self):
#         print("Opening hours:" , self.opening_hours)
# restaurant = Restaurant()
# restaurant.basic()
# restaurant.rating_info()
# restaurant.location()
# restaurant.hours()


# class NumberCollector:
#     numbers = []
#     def collect(self):
#         while True:
#             muha_input = input("Enter a number or stop to finish: ")
#             if muha_input.lower() == "stop":
#                 break
#             try:
#                 number = float(muha_input)
#                 self.numbers.append(number)
#             except ValueError:
#                 print("Please enter a valid number.")
#     def display_numbers(self):
#         if self.numbers:
#             print("Collected numbers: " , self.numbers)
#         else:
#             print("No numbers collected.")
#
# collector = NumberCollector()
# collector.collect()
# collector.display_numbers()

# Задание 1. Класс «Учениk»
# Создай класс Student с конструктором, который принимает:
# имя
# возраст
# класс (например, "9A")
# Добавь метод info(), который выводит данные.


# class Student:
#     name = "Muhammed"
#     age = 17
#     class_name = "11a"
#     def info(self):
#         print("Age:", self.age)
#         print("Class:", self.class_name)
#     def short(self):
#         print("Name:", self.name)
#     def age_info(self):
#         print("Age:", self.age)
# student = Student()
# student.info()
# student.short()
# student.age_info()
#
# class Product:
#     name = "apple"
#     price = 55
#     quantity = 3
#     def total_price(self):
#         print("total price: " , self.price * self.quantity)
#     def details(self):
#         print("name: " , self.name)
#         print("price: " , self.price)
#         print("quantity: " , self.quantity)
# product = Product()
# product.details()
# product.total_price()

# class User:
#     def __init__(self , name , age , email):
#         self.name = name
#         self.age = age
#         self.email = email
#     def info(self):
#         return f"Name:{self.name}\n Age: {self.age}\n Email: {self.email}\n"
#     def is_adult(self):
#         return "Of Age" if self.age >= 18 else "Under Age"
#     def change_name(self,new_email):
#         self.email = new_email
#         return self.email
#
# user1 = User("Muhammed", 17, "Muhammmed@email.com")
# print(user1.info())
# print(user1.is_adult())
#  print(user1.info())

# class Car:
#     def __init__(self , brand , model , year , color):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.color = color
#     def info(self):
#         return f" brand: {self.brand}\n model: {self.model}\n year: {self.year}\n color: {self.color}\n"
#     def repaint(self , new_color):
#         self.color = new_color
#         return self.color
#     def age(self):
#         car_age = 2025 - self.year
#         return f"To the car {car_age} years old"
# car1 = Car ("Toyota", "Camry", 2018, "black")
# print(car1.info())
# print(car1.age())
# car1.repaint("white")
# print(car1.info())



# class Animal:
#     def __init__(self, voice, organs, colors, ves,):
#         self.voice = voice
#         self.organs = organs
#         self.colors = colors
#         self.ves = ves
#     def Animal_voice(self):
#         return "голос"
#     def move(self):
#         return "начать движение"
#     def slip(self):
#         return "спать"
# class Dog(Animal):
#     def __init__(self ,voice, organs, colors, ves, name_dog,poroda, gender):
#         self.voice = voice
#         self.organs = organs
#         self.colors = colors
#         self.ves = ves
#         self.name_dog = name_dog
#         self.poroda = poroda
#         self.gender = gender
#     def dog_voice(self):
#         return f"{self.voice}"
#     def move_dog(self):
#         return f"start moveing{self.name_dog}"
#     def slip_dog(self):
#         return "спать"
# dog = Dog("gaf - gaf", "brain", "black",
#           "8кг",
#           " Rex",
#           "Avcharka",
#           "man")
# print(dog.dog_voice())
# print(dog.move_dog())


# class User:
#     def __init__(self , name , surname , age ):
#         self.name = name
#         self.surname = surname
#         self.age = age
#     def User_name(self):
#         return "muhammed"
#     def User_surname(self):
#         return "kartanbaev"
#     def User_age(self):
#         return "17"
# class User_1(User):
#     def __init__(self,name ,surname ,age , heigh , weight):
#         self.name = name
#         self.surname = surname
#         self.age = age
#         self.height = heigh
#         self.weight = weight


# class User:
#     def init(self , name , surname , age ):
#         self.name = name
#         self.surname = surname
#         self.age = age
#     def User_name(self):
#         return self.name
#     def User_surname(self):
#         return self.surname
#     def User_age(self):
#         return self.age
# class User_1(User):
#     def init(self, name, surname, age, height, weight):
#         self.name = name
#         self.surname = surname
#         self.age = age
#         self.height = height
#         self.weight = weight
#     def User_height(self):
#         return self.height
#     def User_weight(self):
#         return self.weight
#     def move(self):
#         return "Пользователь " + self.name + " начинает движение"
#     def sleep(self):
#         return "Пользователь " + self.name + " спит"
#     def eat(self):
#         return "Пользователь " + self.name + " ест"
# user = User_1()
# user.init("Мухаммед", "Картанбаев", 17, 177, 66)
# print(user.User_name())
# print(user.User_surname())
# print(user.User_age())
# print(user.User_height())
# print(user.User_weight())
# print(user.move())
# print(user.sleep())
# print(user.eat())



# class Account:
#     def __init__(self, owner, balance=0):
#         self.__owner = owner
#         self.__balance = balance
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Пополнение на {amount} успешно. Текущий баланс: {self.__balance}")
#         else:
#             print("Сумма пополнения должна быть положительной.")
#     def withdraw(self, amount):
#         return "Метод 'withdraw' должен быть реализован в подклассе."
#     def get_info(self):
#         return f"Владелец: {self.__owner}, Баланс: {self.__balance}"
# class BasicAccount(Account):
#     def withdraw(self, amount):
#         if amount > self._Account__balance:
#             return "Ошибка! Недостаточно средств на счете."
#         else:
#             self._Account__balance -= amount
#             return f"Снятие {amount} успешно. Текущий баланс: {self._Account__balance}"
# class PremiumAccount(Account):
#     def withdraw(self, amount):
#         if amount > self._Account__balance + 1000:
#             return "Ошибка! Превышен лимит на снятие (минус до -1000)."
#         else:
#             self._Account__balance -= amount
#             return f"Снятие {amount} успешно. Текущий баланс: {self._Account__balance}"
# class VIPAccount(Account):
#     def withdraw(self, amount):
#         commission = 0.05
#         total_with_commission = amount * (1 + commission)
#         if total_with_commission > self._Account__balance:
#             return "Ошибка! Недостаточно средств для снятия с учетом комиссии."
#         else:
#             self._Account__balance -= total_with_commission
#             return f"Снятие {amount} с комиссией 5% (итого: {total_with_commission}) успешно. Текущий баланс: {self._Account__balance}"
#
#
# basic_acc = BasicAccount("dastan", 1000)
# premium_acc = PremiumAccount("atai", 2000)
# vip_acc = VIPAccount("muhammed", 3000)
# basic_acc.deposit(500)
# premium_acc.deposit(1000)
# vip_acc.deposit(1500)
# print(basic_acc.withdraw(1200))
# print(premium_acc.withdraw(2500))
# print(vip_acc.withdraw(1000))
# print(basic_acc.get_info())
# print(premium_acc.get_info())
# print(vip_acc.get_info())
# basic_acc.withdraw(1200)
# premium_acc.withdraw(2500)
# vip_acc.withdraw(1000)

# class Dog:
#     def sound(self):
#         print("Гав")
# class Cat:
#     def sound(self):
#         print("Мяу")
# class Cow:
#     def sound(self):
#         print("Мууу")
# 
# dog = Dog()
# cat = Cat()
# cow = Cow()
# dog.sound()
# cat.sound()
# cow.sound()




# for i in range (1,11):
#     print(i)
# list = {1,2,3,4,5}
# print(list)

# dict = {"name": "muhammed"}
# print(dict)

def count_digits(n):
    count = 0
    if n < 0:
        n = -n
    elif n == 0:
        return 1
    else:
        n = n
    while n > 0:
        n = n // 10
        count += 1
    return count

num = int(input("Enter number: "))
print("Number of digits: ", count_digits(num))







