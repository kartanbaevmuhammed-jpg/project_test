# """
# def это функция в пайтоне
# имеет в себе очень важную роль
# функции пишется для  того чтобы занимимать мало место в коде
# и определенную логику проекта
# одну функцию мы можем использовать не сколько раз
# в разных местах проекта
# """

# def main ():
#     print("hello world")
# main()

# def grade(score):
#     if 90 <= score <= 100:
#         print("Great")
#     elif 70 <= score <= 89:
#         print("Good")
#     elif 50 <= score <= 69:
#         print("Satisfactory")
#     elif 0 <= score < 50:
#         print("Badly")
#     else:
#         print("Error")
# grade(100)

# def temp():
#     temperature = int(input("enter temperature: "))
#     if temperature < 0:
#         print("cold")
#     elif temperature > 100:
#         print("boiling")
#     else:
#         print("steam")
# temp()
#
# def count_positive():
#     total_inputs = 0
#     positive_count = 0
#     negative_count = 0
#     while total_inputs < 5:
#         number = int(input("enter a number: "))
#         total_inputs += 1
#         if number > 0:
#             print("positive number: ", number)
#             positive_count += 1
#         elif number < 0:
#             print("negative number: ", number)
#             negative_count += 1
#         else:
#             print("zero:", number)
#     print("positive count number:", positive_count)
#     print("negative count number:", negative_count)
# count_positive()

# def multiplication():
#     a = int(input("enter a number: "))
#     for i in range(1, 11):
#         print(a, "*", i, "=", a * i)
# multiplication()
#
# def password():
#     a = 1234
#     count = 0
#     while count < 3:
#         g = int(input("enter password: "))
#         if g == a:
#             count += 1
#             print("access allowed")
#             break
#         else:
#             count += 1
#             print("access denied")
# password()

def add_purchase(purchase_list):
    item = input("Enter item name: ")
    price = int(input("Enter price: "))
    purchase = {"item": item, "price": price}
    purchase_list.append(purchase)
    print("Purchase added!")
def show_list(purchase_list):
    if not purchase_list:
        print("The shopping list is empty.")
    else:
        i = 0
        while i < (purchase_list):
            purchase = purchase_list[i]
            print(str(i + 1) + "." + purchase["item"] + "-" + str(purchase["price"]) + "som")
            i += 1
def remove_purchase(purchase_list):
    show_list(purchase_list)
    if purchase_list:
        number = int(input("Enter the number of the purchase to remove: "))
        if 1 <= number <= (purchase_list):
            removed = purchase_list.pop(number - 1)
            print("Removed: " + removed["item"])
        else:
            print("Invalid number!")
def total_sum(purchase_list):
    total = 0
    i = 0
    while i < (purchase_list):
        total += purchase_list[i]["price"]
        i += 1
    print("Total sum: " + str(total) + "som")
def main_menu():
    shopping_list = []
    while True:
        print("--- Choose an action ---")
        print("1 - Add a purchase")
        print("2 - Show shopping list")
        print("3 - Remove a purchase")
        print("4 - Calculate total sum")
        print("5 - Exit")
        choice = input("Your choice: ")
        if choice == "1":
            add_purchase(shopping_list)
        elif choice == "2":
            show_list(shopping_list)
        elif choice == "3":
            remove_purchase(shopping_list)
        elif choice == "4":
            total_sum(shopping_list)
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid input. Please choose from 1 to 5.")

main_menu()


# check_password()

# Electronic Library
# def get_password():
#     return input("Enter password: ")
# def analyze_password(password):
#     letters = 0
#     digits = 0
#     length = len(password)
#     for char in password:
#         if char.isalpha():
#             letters += 1
#         elif char.isdigit():
#             digits += 1
#     if letters == 0:
#         print("Weak password: no letters")
#     elif digits == 0:
#         print("Weak password: no digits")
#     elif length < 6:
#         print("Weak password: less than 6 characters")
#     else:
#         print("Strong password")
# def check_password():
#     password = get_password()
#     analyze_password(password)

# def add_book(library):
#     title = input("Enter book title: ")
#     author = input("Enter author: ")
#     book = {"title": title, "author": author}
#     library.append(book)
#     print("Book added")
# def show_books(library):
#     print("List of books:")
#     i = 0
#     while i < 1:
#         if library == []:
#             print("The library is empty.")
#         i = i + 1
#     number = 1
#     for book in library:
#         print(number, ".", book["title"], "-", book["author"])
#         number = number + 1
# def delete_book(library):
#     title = input("Enter the title of the book to delete: ")
#     i = 0
#     while i < len(library):
#         if library[i]["title"] == title:
#             library.pop(i)
#             print("Book deleted")
#         i = i + 1
#     print("Book not found!")
# def search_book(library):
#     title = input("Enter the title of the book to search: ")
#     i = 0
#     while i < len(library):
#         if library[i]["title"] == title:
#             print("Author:", library[i]["author"])
#         i = i + 1
#     print("Book not found")
# def show_count(library):
#     count = 0
#     for a in library:
#         count = count + 1
#     print("Total books:", count)
# def menu():
#     library = []
#     while True:
#         print()
#         print("--- Electronic Library ---")
#         print("1 - Add book")
#         print("2 - Show all books")
#         print("3 - Delete book")
#         print("4 - Search book")
#         print("5 - Total books")
#         print("6 - Exit")
#         choice = input("Choose an option: ")
#         if choice == "1":
#             add_book(library)
#         elif choice == "2":
#             show_books(library)
#         elif choice == "3":
#             delete_book(library)
#         elif choice == "4":
#             search_book(library)
#         elif choice == "5":
#             show_count(library)
#         elif choice == "6":
#             print("Goodbye")
#             break
#         else:
#             print("Invalid choice")
# menu()

# def create_account(name, balance):
#     return {"name": name, "balance": balance}
# def deposit(account, amount):
#     account["balance"] += amount
#     print("New balance:", account["balance"])
# def withdraw(account, amount):
#     if amount <= account["balance"]:
#         account["balance"] -= amount
#         print("New balance:", account["balance"])
#     else:
#         print("Not enough money!")
# def show_balance(account):
#     print(account["name"], "balance:", account["balance"])
# name = input("enter a name: ")
# balance = int(input("Start balance: "))
# account = create_account(name, balance)
# while True:
#     print("1 - Deposit")
#     print("2 - Withdraw")
#     print("3 - Show")
#     print("4 - Exit")
#     choice = int(input("Choose: "))
#     if choice == 1:
#         deposit(account, int(input("Amount: ")))
#     elif choice == 2:
#         withdraw(account, int(input("Amount: ")))
#     elif choice == 3:
#         show_balance(account)
#     elif choice == 4:
#         print("Goodbye!")
#         break
#     else:
#         print("invalid option")
























