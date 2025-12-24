####  for  ####
#### range(start,stop,step) #####

# for a in range(0, 10+1 , 1):
#     print(a)

# a = int(input("enter a number"))
# for num in range(1 , 10 , 1):
#     print(a , "*"  ,num, "=" , num*a)

# a = input("Enter a word: ")
# for i in range(1):
#     if a.lower() == "bmw" or a.lower() == "mers":
#         print(a.title())
#     else:
#         print(a.upper())

# for a in range (1,51):
#     if a % 2 == 0:
#         print(a , "chetnye")
#     else:
#         print(a , "ne chetnye")

# n = int(input("enter a number: "))
# print("Even and Odd:")
# for i in range(1, n + 1):
#     if i % 2 == 0:
#         print("Even:", i)
#     else:
#         print("Odd:", i)

# n = int(input("enter a number:"))
# even = ""
# odd = ""
# for i in range(1, n + 1):
#     if i % 2 == 0:
#         even += str(i) + " "
#     else:
#         odd += str(i) + " "
# print("even:", even)
# print("odd:", odd)

# a = input("enter a words:")
# for i in range (1 , 10 , 1):
#     print(a ,"")

# a = int(input("Enter a number: "))
# even_count = 0
# for a in range(1, 10):
#     if a % 2 == 0:
#         print(a, "even")
#         even_count += 1
# print("Total even numbers:", even_count)
# b = int(input("Enter a number: "))
# n = 1
# odd_count = 0
# while n <= 10:
#     if n % 2 == 1:
#         print(n, "odd")
#         odd_count += 1
#     n += 1
# print("Total odd numbers:", odd_count)
#
# a = int(input("Enter start number: "))
# b = int(input("Enter stop number: "))
# for x in range(a, b + 1):
#     print("Multiplication table for", x)
#     for y in range(1, 11):
#         z = x * y
#         if z % 2 == 0:
#             print(x, "x", y, "=", z, "even")
#         else:
#             print(x, "x", y, "=", z, "odd")

# a = "1234"
# for b in range(3):
#     g = input("enter a password: ")
#     if a == g:
#         print("access allowed.")
#         break
#     else:
#         print("incorrect password.")
# else:
#     print("access denied. attempts are over.")


# b = input("enter a password: ")
# n = int(input("enter a number: "))
# a = "python123"
# while True:
#     if b == a:
#         print("YOU GUESS IT!")
#         break
#     else:
#         print("TRY AGAIN PLEASE")
# for i in range(1, n + 1):
#     if i % 2 == 0:
#         print(i, "EVEN")
#     else:
#         print(i, "ODD")