#String => anything that is encosed between'single quotes' or "Double quotes"

# d = 'Hello World'
# print(d)
# print(type(d))

#Indexoing => a unique Address given to each character in a String & it strts from 0

#P  Y   T   H   O   N
#0  1   2   3   4   5

#Postive Indexing => starts from 0 to n-1
# a = 'Python Programming'
# print(a[3])  #H
# print(a[5])  #i
# print(a[15]) #i

#Negative Indexing => starts from -1 to -n
# b = 'Python Programming'
# print(b[-3])  #i
# print(b[-14])  #o

#Slicing => extracting a part of the string from the whole string

#P  Y   T   H   O   N
#0  1   2   3   4   5

#positive Slicing

# c = 'Python'
# print(c[2:5]) #TH

# d ='Python Programming'
# print(d[7:14])
# print(len(d[0:6]))
# print(len(d[0:7]))

# print(d[7:])
# print(d[:6])

#negative slicing

# d = 'Python Programming'
# print(d[:-12])
# print(d[-11:-4])

#Stepping

# e = 'Python Programming'
# print(e[4:16:2])

# print(e[::3])

# print(e[::1])
# print(e[::-1])

# s = 'Hello' => String
# print(s.upper())

# d = ['Hello']  => Dictionary
# print(len(s))

#String Methods

# #Upper()
# a = 'Hello'
# print(a.upper())
# print(a)

#Lower()
# print(a.lower())
# print('hello world'.capitalize())
# print('hello world'.title())
# print(a.startswith('f'))
# print(a.endswith('f'))
# print(a.count('l'))
# print(a.index('e'))
# print(a.find('z'))

# print('   Hello world   '.strip())

# d = 'Python,is,a,High Level Language'
# print(d.split(','))

# #Split funct
# num = input('ENter the list of number using spaces : ')
# print('Numbers : ',num)
# print(num.split())

# #find sum of nos by getting a list from nos
# g = 'Hello'
# print(' '.join(g))
# print('-'.join(g))

#Write the program to print table of 7 using for loop
# n = int (input("enter any no :"))    
# for i in range(1,11):
#     print(f'{n} x {i} = {n*i}')

# i = 0 
# while i < 11:
#     print(f'{n} x {i} = {n*i}')
#     i = i + 1

# #Write a program to find a length of string without using in-built function
# str = input('Enter any string: ')
# count = 0
# for i in str:
#     count += 1
# print("Length of string =", count)

# #Find the the length of list taking list as a input from user
# lst = input('Enter list separated by spaces: ').split()
# count = len(lst)
# print("Length of list =", count)

# lst = input('Enter list elements separated by spaces: ').split()
# count = 0
# for i in lst:
#     count += 1
# print("Length of list =", count)

#Find the maximum element in the list taking list as any input from the user without using in-built function
# lst = input("Enter num list seperated by spaces : ").split()
# mNo = int(lst[0])
# for i in lst:
#     i = int(i)
#     if i > mNo:
#         mNo = i
# print('Greatest No is ',mNo)

#Nested for loop
# a = [1,2,3]
# b = ['a','b','c']
# for i in a:
#     for j in b:
#         print(i,j)

# # *
# # **
# # ***
# # ****
# for i in range(1,5):
#     for j in range(1,i+1):
#         print("*",end = ' ')
#     print("")

# rows = 3
# for i in range(1,rows+1):
#     for j in range(i):
#         print('*',end = '')
#     print()

# while True:
#     print('------------MENU----------')
#     print('1. Pizza       - Rs. 150')
#     print('2. Burger      - Rs. 80')
#     print('3. French Fries - Rs. 60')
#     print('4. Hot Coffee  - Rs. 40')
#     print('5. Cold Coffee - Rs. 50')
#     print('6. Exit')

#     total = 0

#     while True:
#         ch = int(input("Enter your choice: "))

#         if ch == 1:
#             total += 150
#             print("Pizza added to bill")

#         elif ch == 2:
#             total += 80
#             print("Burger added to bill")

#         elif ch == 3:
#             total += 60
#             print("French Fries added to bill")

#         elif ch == 4:
#             total += 40
#             print("Hot Coffee added to bill")

#         elif ch == 5:
#             total += 50
#             print("Cold Coffee added to bill")

#         elif ch == 6:
#             break

#         else:
#             print("Invalid choice!")

#     print("----------------------------")
#     print("Total Bill = Rs.", total)
#     print("----------------------------")

#     again = input("Do you want to continue? (yes/no): ")

#     if again.lower() != 'yes':
#         print("Thank you! Visit Again.")
#         break

