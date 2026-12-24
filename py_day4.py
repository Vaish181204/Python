# List Comprehension
# its used to create a new list from existing iterable with the help of for loop

# [Logic for loop iterable]
# f = ['Yellow','red','Brown','Blue']
# new_list = [i.upper() for i in f]
# print(new_list)

# t=[2,4,6,8,10]
# # find the square of each element in a list with help of list comprehension
# square_list = [i**2 for i in t]
# print(square_list)

# write a program taking list of numbers as a input from the user
# and convert all numbers in integer in a list with the help
# of list comprehension 
# user_input = input("Enter the list of numbers separated by space: ")
# numbers = [int(x) for x in user_input.split()]
# print(numbers)

# List comprehension with if statement
# write a program to find even numbers from a list with the help of list comprehension

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even_numbers = [i for i in numbers if i % 2 == 0]
# print(even_numbers)

# write a program to find even numbers from range of 1,50 with the help of list comprehension
# even_numbers = [i for i in range (1,51) if i%2 ==0]
# print(even_numbers)

# list comprehension with if else statement
# [true if condition else false for loop iterable]
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# result = [f'{i}: Even' if i% 2 == 0 else f'{i} is Odd' for i in numbers]
# print(result)

# write a program to filter only string that has vowels in it from a list with the help of list comprehension
# strings = ['apple', 'banana', 'cherry', 'date', 'elderberry','xyz', 'pqr', 'stuv']
# vowel_strings = [i for i in strings if any(c in 'aeiou' for c in i)]
# print(vowel_strings)

# write a program to find armstong number
# def is_armstrong(num):
#     sum = 0
#     for i in str(num):
#         sum += int(i)**len(str(num))
#     return sum == num
# print(is_armstrong(153))  
# print(is_armstrong(321))

# def is_armstrong(num):
#     while num > 0:
#         digit = num % 10
#         sum += digit ** len(str(num))
#         num //= 10
#     return sum == num
# print(is_armstrong(153))

# User Defined Function
# - Non Parameterized Function
# - Parameterized Function
# - Default Parameterized Function
# - Arbitrary Parameterized Function
# - Keyword Parameterized Function
# - Lambda Function

# create a user defined function for addition of two numbers
# def add_numbers(a,b):
#     return a+b
# print(add_numbers(5,10))    

# # create a user defined function for inbuilt functions like len(), max(), min(), sum()

# def my_len(lst):
#     count = 0
#     for i in lst:
#         count+=1
#     return count
# print(my_len([1,2,3,4,5]))

# def my_max(lst):
#     maximum = lst[0]
#     for i in lst:
#         if i > maximum:
#             maximum = i
#     return maximum
# print(my_max([15,26,9,34,12]))

# def my_min(lst):
#     minimum = lst[0]
#     for i in lst:
#         if i < minimum:
#             minimum = i
#     return minimum
# print(my_min([15,26,9,34,12]))

# def display():
#     print("Hello World")
# display()

#default parameterized function
# def demo(f,l,country='India'):
#     print(f"First Name: {f}")
#     print(f"Last Name: {l}")
#     print(f"Country: {country}")

# demo('John','Doe')

# arbitary parameterized function
# def add(*args):
#     sum=0
#     for i in args:
#         sum=sum+i
#     return sum
# print(add(1,2,3,4,5))

# def demo(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
# print(demo(name='John', age=30, country='USA'))

# lambda function - is also called anonymous function
#                  - function is written in one line 
#                  - it id defined using lambda keyword

# Write a Program to find a cube of number using lambda function
# x = lambda a: a**3
# print(x(4))

# # write a lambda function of addition on 3 numbers
# c = lambda a,b,c: a+b+c
# print(c(5,10,15))

# print((lambda x,y,z: x+y+z)(5,10,15))

# write a program to find out greater number among 2 numbers 
# using lambda function
# greater = lambda x, y: x if x > y else y
# print(greater(7, 10))

# #write a program to check whether the number is palindrome or not using lambda function
# is_palindrome = lambda num: 'palindrome' if str(num) == str(num)[::-1] else 'not palindrome'
# print(is_palindrome(121))  # True
# print(is_palindrome(123))  # False

# t = ['Hello','tenet','mom','world','python']
# for i in t:
#     print(is_palindrome(i))

# # write a program to convert gender into numbers
# # Female - 1
# # Male - 0
# genders = ['male', 'female', 'female', 'male', 'female']
# for i in genders:
#     print((lambda gender: 1 if gender == 'female' else 0)(i))

# # Higher Orders Functions - map,Reduce,Filter

# # exception Handling

# d = [3,2,1,0,-1,-2,-3]
# try:
#     for i in d:
#         print(10/i)
# except ZeroDivisionError:
#     print("Error: Division by zero is not allowed.")

#Module => collection od functions, class, objs & attributes
#        => is a python file

#Package => is a collection of modules
#        => just a folder
#        => folder has _init_.py python file 