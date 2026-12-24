# Format StringLiterals
# F-String
# Format Method
# % operator 

# a = int(input('Enter 1st no: '))
# b = int(input('Enter 2nd no: '))

# print('The Addition of ',a,' + ',b,' = ',a+b)  # Concatenation
# print(f'The Addition of {a} + {b} = {a+b}')  # F-String

# c= a+b
# print(F'The Addition of {a} + {b} = {c}')# F-string

# print(f"The value in a = {a} and b = {b}")

#format method
# print('The value in a = {}'.format(a))
# print('The value in b = {}'.format(b))
# print('The Addition of {} + {} = {}'.format(a,b,a+b))

#% operator
# a = int(input('Enter 1st no: '))
# b = input('Enter the String: ')
# print('The value in a = %d' %(a))
# print('The value in b = %s' %(b))

# Operators

#Arithmetic Operators
# +, -, *, /, %, **,//

# print(10/2)  # Division
# print(7%2) # Modulus
# print(3//2) # Floor Division
# print(2**3) # Exponentiation

#Comparison Operators
#<,>,<=,>=,==,!=

# print(True == 1) # True
# print('False' == 0) # False
# print(False == 0) # True

#Logical Operators
#and, or, not

# print(True and True and True and 1 and 1 and 1 and 0)
# print(True and False)
# print(False and True)
# print(False and False)
# print(True or True)

# print(True or True)
# print(True or False)    
# print(False or True)
# print(False or False)

# print(not True)
# print(not False)

#Assignment Operators
#+=, -=, *=, /=, %=, **=, //=

# a = 9 
# # a += 4 # a += 1 => a = a + 1
# # print(a)

# a -= 20
# print(a)

#Identity Operators
# is, is not

# print(4 is 4) # compares the location of the object in memory
# a = 4
# b = 5
# print(a is b) # compares the location of the object in memory

# x = [1,2,3,4]
# y = [1,2,3,4]
# # print(x is y) # compares the location of the object in memory
# # print (x == y) 
# # print(id(x))
# # print(id(y))

# print(x is not y)

#Membership Operators
# in, not in

# print(4 in [1,2,3,4]) # True
# print('4' in '444') # True
# print('4' not in '444') # False

#Typecasting
#int(), float(), str(), bool()

# a = 8 
# a = 7.5
# a = 'Hello'
# a = float('7.6')
# a = True
# a = False
# a = int(a) # Typecasting to int
# print(a)
# print(type(a))

#Float()
# b = 6
# b = 7.6
# b = "hello"
# b = '6'
# b = True
# b = False
# b = float(b) # Typecasting to float
# print(b)
# print(type(b))

#Str()
# c = 8
# c = 9.8
# c = True
# c = str(c) # Typecasting to str
# print(c)
# print(type(c))

#Bool()
# d = 78
# d = 0
# d = -65
# d = -9.37
# d = -0.000000005
# d = 'hellooo'
# d = False
# d = ''
# d = bool(d) # Typecasting to bool
# print(d)
# print(type(d))

#Conditional Statements
# if, if-else, if-elif, nested if, short hand if, short hand if-else

# if False:
#     print('Hello, World!')
# else:
#     print('Hello, Python!')

#Write a code to take age input from user and check whether 
# individual is eligible to vote or not. (Voting age is 18)

# age = int(input('Enter your age: '))
# if age >= 18:
#     print('You are eligible to vote.')  
# else:
#     print('You are not eligible to vote.')

#Write a program to check whether a no is even or odd 
# take input from user

# no = int(input('Enter a number: '))
# if no % 2 == 0:
#     print(f'The number {no} is Even.')
# else:
#     print(f'The number {no} is Odd.')

#Write a program to find greatest no among 2 nos

# no1 = int(input('Enter 1st number: '))
# no2 = int(input('Enter 2nd number: '))
# if no1 > no2:
#     print(f'The greatest number is {no1}.')
# elif no2 > no1:
#     print(f'The greatest number is {no2}.')
# else:
#     print('Both numbers are equal.')

#Create a menu system Displaying the food item
#a customer will order a item and price will displayed for
# the selected item using if-elif statement

# print('Menu:')
# print('\t1. Burger - Rs. 150')
# print('\t2. Pizza - Rs. 200')
# print('\t3. Pasta - Rs. 120')
# choice = int(input('Enter your choice (1-3): '))
# if choice == 1:
#     print("You have selected Burger. Price: 150")
# elif choice == 2:
#     print("You have selected Pizza. Price: 200")
# elif choice == 3:
#     print("You have selected Pasta. Price: 120")
# else:
#     print("Invalid choice.")

# #able to select multiple items and display the total price of the selected items using if-elif statement
# total_price = 0
# while True:
#     choice = int(input('Enter your choice (1-3) or 0 to finish: '))
#     if choice == 0:
#         break
#     if choice == 1:
#         total_price += 150
#     elif choice == 2:
#         total_price += 200
#     elif choice == 3:
#         total_price += 120
# print(f"Total price: {total_price}")

#Write a program to find a string contains vowels
# str = input('Enter a string: ')
# if 'a' in str or 'e' in str or 'i' in str or 'o' in str or 'u' in str or 'A' in str or 'E' in str or 'I' in str or 'O' in str or 'U' in str:
#     print('The string contains vowels')
# else:
#     print('The string does not contain vowels')

# vowels = ['a', 'e', 'i', 'o', 'u']
# str = input('Enter a string: ')
# if any(char in vowels for char in str):
#     print(f'The string contains vowels such as: {", ".join(set(char for char in str if char in vowels))}')
# else:
#     print(f'The string does not contain vowels such as: {", ".join(set(char for char in str if char in vowels))}')

#Check whether a given is in the range or not (40-60)
# no = int(input('Enter a number: '))
# if 40 <= no <= 60:
#     print(f'The number {no} is in the range of 40-60.')
# else:
#     print(f'The number {no} is not in the range of 40-60.')

#Nested IF
# n = 5
# if n < 7:
#     print(f'n = {n}')

#     if n > 10:
#         print('Greater')
#         if n != False:
#             print('Zero')

#     else:
#         print('Smaller')
#         if n != True:
#             print('True')   

#short hand if

# age = 19
# if age >= 18: print('You are eligible to vote.')

# no = 4
# if no % 2 == 0: print(f'The number {no} is Even.')

# no = 6
# #true Statement if condition else false Statement => syntax

# print('The number is Even.') if no % 2 == 0 else print('The number is Odd.')

#Reverse a string 
# a = 'Hello'
# print(a[:])
# print(a[::])
# print(a[::1]) 
# print(a[::-1]) #reverse a string

# #to check a string is a palidrome or not
# str = input('Enter a string: ')
# if str == str[::-1]:
#     print(f'The string "{str}" is a palindrome.')
# else:
#     print(f'The string "{str}" is not a palindrome.')

# print(f'{str} is a palindrome.') if str == str[::-1] else print(f'{str} is not a palindrome.')