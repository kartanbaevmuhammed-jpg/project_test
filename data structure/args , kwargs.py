# def atai (*args):
#     print("atai" , args ,)
#
# atai(1,2,3,4 , "muhammed")
# def calculate(*args):
#     if len(args) == 0:
#         print("error")
#     else:
#         total = 0
#         for smelo in args:
#             total += smelo
#         print("total summa:", total)
#
# calculate()

# def max_number(*numbers):
#     max_num = numbers[0]
#     for number in numbers:
#         if number > max_num:
#             max_num = number
#             print("Максимальное число:", max_num)
#
#
# max_number(22, 76, 44)
# def even_num(nums):
#     atai = 0
#     for muha in nums:
#         if muha % 2 == 0:
#             atai += 1
#     print("even count: " , atai)
#
# even_num([1,2,3,4,5])
#
# def positive_negative(*nums):
#     atai = 0
#     dosya = 0
#     for num in nums:
#         if num > 0:
#             atai += 1
#         elif num < 0:
#             dosya += 1
#     print("positive count: " , atai)
#     print("negative count: " , dosya)
#
# positive_negative(1,2,3,4,5,-5,-4,-3,-2,-1)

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

# def even_odd(*num):
#
#     for nums in num:
#         if nums % 2 == 0:
#             even += nums
#         elif nums % 2 == 1:
#             odd += nums
#     print("even:", even)
#     print("odd:", odd)
#
# even_num(1,2,3,4,5,6,7,8,9,10)

# def even_odd(*num):
#     even_numbers = []
#     odd_numbers = []
#     for n in num:
#         if n % 2 == 0:
#             even_numbers.append(n)
#         else:
#             odd_numbers.append(n)
#     print("even", even_numbers)
#     print("odd", odd_numbers)
#
# even_odd(1, 2, 3, 4, 5, 6, 7)

# def calculate(*args):
#     muha = ""
#     atai = 0
#     for item in args:
#         count = 0
#         for dastan in item:
#             count = count + 1
#         print(item, "-", count, "letters")
#         if count > atai:
#             atai = count
#             muha = item
#     else:
#         print("LONGEST STRING:", muha ,"\nLETTER" ,  atai)
#
# calculate("muhammed", "atai", "dastan")

########## HOME WORK NUMBER: 1 ##########
# def total_sum(*args):
#     muha = 0
#     for atai in args:
#         muha = muha + atai
#     print("total summa =", muha)
#
# total_sum(1, 2, 3, 4, 5)

########## HOME WORK NUMBER: 2 ##########
# def average_length(*args):
#     muha = 0
#     for atai in args:
#         muha = muha + len(atai)
#     average = muha / len(args)
#     print("AVERAGE LENGTH: ", average)
#
# average_length("muhammed", "dastan", "atai")

########## HOME WORK NUMBER: 3 ##########
# def analiz_numbers(*args):
#     atai = args[0]
#     muha = args[0]
#     for num in args:
#         if num < atai:
#             atai = num
#         elif num > muha:
#             muha = num
#     print("big number:", muha)
#     print("small number:", atai)
#
# analiz_numbers(2 , 1234 , 3 , 1000)

########## HOME WORK NUMBER: 4 ##########
# def string_concatenation(*args):
#     return "".join(args)
# result = string_concatenation("hello","world")
# print(result)

########## HOME WORK NUMBER: 5 ##########
# def analize_text(*args):
#     total = 0
#     for item in args:
#         total = total + len(item)
#         print("total quantity: " , total)
#
# analize_text("fhuegfyyeigtwhegr8ewouigh")

########## HOME WORK NUMBER: 6 ##########
# def povtoreniya(*args):
#     for word in args:
#         count = 0
#         for other in args:
#             if word == other:
#                 count += 1
#         if count > 1:
#             print("repeated words: " ,  word , count)
#         else:
#             print("appears only once:\n " , word)
#
# povtoreniya("python", "python", "java", "html", "c++")

########## HOME WORK NUMBER: 7 ##########
# def vozrastanie(*args):
#     previous = args[0]
#     for number in args[1:]:
#         if number < previous:
#             print("error , please try again")
#             return
#         previous = number
#     print("ascending order is correct")
#
# vozrastanie(1, 2, 3, 4, 5,3)

########## HOME WORK NUMBER: 8 ##########
# def argument_unpacking(*args):
#     for item in args:
#         print(item , ":" , type(item))
#
# argument_unpacking(1, "python", 1.3)

########## HOME WORK NUMBER: 9 ##########
# def short_word(*args):
#     short = args[0]
#     for word in args:
#         if len(word) < len(short):
#             short = word
#             print("the shortest word: " , short)
#
# short_word("python" , "c++", "ew")

######### HOME WORK NUMBER: 10 ##########
# def guess_number(*args):
#     secret = 77
#     for num in args:
#         if num == secret:
#             print("YOU GUESSED SECRET NUMBER" , num)
#         else:
#             print("TRY AGAIN" , num)
#
# guess_number(1, 77 , 5)






