# def main(a):
#     if a == 1:
#         return 1
#     return a + main(a-1)
# print(main(9))


# print("--START--")
# def countdown(n):
#     if n <= 0:
#         return
#     print(n)
#     countdown(n - 1)
#
# countdown(9)
# print("--FINISH--")

# def count_list(lst):
#     if len(lst) == 0:
#         return 0
#     else:
#         return 1 + count_list(lst[1:])
#
# print(count_list([1,2,3,4,5,6,7,8,9]))

# def power(x, n):
#     if n == 0:
#         return 1
#     elif n == 1:
#         return x
#     return x * power(x, n - 1)
#
# print(power(2, 5))


# def is_palindrome(num):
#     muha = str(num)
#     return muha == muha[::-1]
#
#
# print("is palindrome: " ,is_palindrome(123321) )
# print("is not palindrome: " , is_palindrome(121212) )

# def gcd(a, b):
#     while b:
#         a , b = b , a % b
#     return a
#
# print(gcd(25 , 29))
#
# def is_sorted(lst):
#      if len(lst) <= 1:
#          return True
#      elif lst[0] > lst[1]:
#          return False
#      else:
#          return is_sorted(lst[1:])
#
# print("is_sorted([1, 2, 3, 4, 5]) -->", is_sorted([1, 2, 3, 4, 5]))
# print("is_sorted([5, 3, 4]) -->", is_sorted([5, 3, 4]))
# print("is_sorted([]) -->", is_sorted([]))
# print("is_sorted([7]) -->", is_sorted([7]))

# def count_digits(n):
#     if abs(n) < 10:
#         return 1
#     return 1 + count_digits(n / 10)
#
# print(count_digits(123456789))
# print(count_digits(123456789))
# print(count_digits(123456789))

# def sum_list(lst):
#     if not lst:
#         return 0
#     return lst[0] + sum_list(lst[1:])
#
# print(sum_list([1,2,3,4,5,6,7,8,9]))

# def find_max(lst):
#     if len(lst) == 1:
#         return lst[0]
#     max_in_rest = find_max(lst[1:])
#     return lst[0] if lst[0] >max_in_rest else max_in_rest
#
# print(find_max([1,2,3,4,5,6,7,8,9]))

# def count_vowels(string):
#     vowels = ['a', 'e', 'i', 'o', 'u']
#     if not string:
#         return 0
#     return (1 if string[0] in vowels else 0) + count_vowels(string[1:])
#
# print(count_vowels("hello , world"))

# def print_reverse(lst):
#     if not lst:
#         return
#     print_reverse(lst[1:])
#     print(lst[0] , end=" ")
#
# print_reverse([1,2,3,4,5,6,7,8,9])


# def insertion_sort(arr):
#     i = 1
#     while i < len(arr):
#         key = arr[i]
#         j = i - 1
#         while j >= 0 and arr[j] > key:
#             arr[j + 1] = arr[j]
#             j -= 1
#         arr[j + 1] = key
#         i += 1
#     return arr
#ddddd
# print(insertion_sort([1,2,3,4,5,7,6,9,8]))
#
# def sort_odd_indices(lst):
#     return sorted([lst[i]
#     for i in range(1, len(lst), 2)])
#
# print(sort_odd_indices([10, 3, 8, 1, 5, 7, 2]))
#
#

# def sort_odd_indices(lst):
#     for i in range (1, len(lst), 2):
#         return sorted(lst[i])
#
#
# print(sort_odd_indices([10, 3, 8, 1, 5, 7, 2]))

# 🧩 Задание: Поиск числа в списке
# Дан список чисел:
# nums = [10, 5, 20, 3, 7]
# Напишите функцию find_number(lst), которая выполняет следующие действия:
# Просит пользователя ввести число с клавиатуры.
# Проверяет, действительно ли пользователь ввёл число, а не буквы.
# Если введено число — перевести его в тип int.
# Проверить, содержится ли это число в списке.
# Вывести один из вариантов:
# "Есть в списке" — если число найдено.
# "Нет в списке" — если числа нет.
# "Ввод должен быть числом!" — если пользователь ввёл не число.

# nums = [10, 5, 20, 3, 7]
#
# def find_number(lst):
#     user_input = input("Введите число: ")
#     if user_input.lstrip('-').isdigit():
#         num = int(user_input)
#         if num in lst:
#             print("Есть в списке")
#         else:
#             print("Нет в списке")
#     else:
#         print("Ввод должен быть числом!")
#
# find_number(nums)


nums = [10, 5, 20, 3, 7]
def find_number(lst):
    muha = input("Enter a number: ")
    if not muha.lstrip("-").isdigit():
        print("Please enter a valid integer.")
        return
    num = int(muha)
    if num in lst:
        print("is on the list")
    else:
        print("not in the list")


find_number(nums)


