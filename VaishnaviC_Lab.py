# # Accept employee details
# name = input("Enter Employee Name: ")
# basic_salary = float(input("Enter Basic Salary: "))

# # Calculate allowances and deductions
# hra = basic_salary * 0.20
# da = basic_salary * 0.10
# pf = basic_salary * 0.12

# # Calculate gross and net salary
# gross_salary = basic_salary + hra + da
# net_salary = gross_salary - pf

# # Display employee details
# print("\n------- EMPLOYEE SALARY DETAILS -------")
# print("Employee Name:", name)
# print("Basic Salary:", basic_salary)
# print("HRA (20%):", hra)
# print("DA (10%):", da)
# print("PF Deduction (12%):", pf)
# print("---------------------------------------")
# print("Gross Salary:", gross_salary)
# print("Net Salary:", net_salary)

# # Accept marks for five subjects
# m1 = float(input("Enter marks for Subject 1: "))
# m2 = float(input("Enter marks for Subject 2: "))
# m3 = float(input("Enter marks for Subject 3: "))
# m4 = float(input("Enter marks for Subject 4: "))
# m5 = float(input("Enter marks for Subject 5: "))

# # Calculate total and percentage
# total = m1 + m2 + m3 + m4 + m5
# percentage = total / 5

# # Check pass/fail and calculate grade
# if m1 < 40 or m2 < 40 or m3 < 40 or m4 < 40 or m5 < 40:
#     grade = "Fail"
# elif percentage >= 90:
#     grade = "A"
# elif percentage >= 75:
#     grade = "B"
# elif percentage >= 60:
#     grade = "C"
# elif percentage >= 40:
#     grade = "D"
# else:
#     grade = "Fail"

# # Display result
# print("\n------- STUDENT RESULT -------")
# print("Total Marks:", total, "/ 500")
# print("Percentage:", percentage, "%")
# print("Grade:", grade)

# num = int(input("Enter a number: "))

# count = 0
# factors = []

# # Check factors using loop
# for i in range(1, num + 1):
#     if num % i == 0:
#         count = count + 1
#         factors.append(i)

# # Check whether number is prime or not
# if num > 1 and count == 2:
#     print(num, "is a Prime Number")
# else:
#     print(num, "is Not a Prime Number")
#     print("Factors are:", factors)

# # Accept a sentence from the user
# sentence = input("Enter a sentence: ")

# # Split sentence into words
# words = sentence.split()

# # Count total words
# total_words = len(words)

# # Initialize counters
# vowels = 0
# consonants = 0

# # Count vowels and consonants
# for ch in sentence.lower():
#     if ch.isalpha():
#         if ch in 'aeiou':
#             vowels += 1
#         else:
#             consonants += 1

# # Find longest word
# longest_word = max(words, key=len) if words else ""

# # Reverse word order
# reverse_sentence = " ".join(words[::-1])

# # Display results
# print("\n------ SENTENCE ANALYSIS ------")
# print("Total number of words:", total_words)
# print("Number of vowels:", vowels)
# print("Number of consonants:", consonants)
# print("Longest word:", longest_word)
# print("Sentence in reverse order:", reverse_sentence)

# # Accept 10 integer values
# numbers = []

# for i in range(10):
#     num = int(input("Enter a number: "))
#     numbers.append(num)

# # Remove duplicate values
# unique_numbers = list(set(numbers))

# # Find second-largest distinct number
# if len(unique_numbers) >= 2:
#     unique_numbers.sort()
#     second_largest = unique_numbers[-2]
#     print("\nSecond Largest Distinct Number:", second_largest)
# else:
#     print("\nSecond largest distinct number does not exist.")

# # Sort remaining values in ascending order
# unique_numbers.sort()
# print("Sorted List:", unique_numbers)

# # Convert list into tuple
# result = tuple(unique_numbers)
# print("Tuple:", result)

# # Create an empty dictionary
# students = {}

# # Accept names and marks of five students
# for i in range(5):
#     name = input("Enter student name: ")
#     marks = float(input("Enter marks: "))
#     students[name] = marks

# # Search for a student
# search_name = input("\nEnter student name to search: ")

# if search_name in students:
#     print("Student Found!")
#     print("Name:", search_name)
#     print("Marks:", students[search_name])

#     # Update student marks
#     new_marks = float(input("Enter updated marks: "))
#     students[search_name] = new_marks
#     print("Marks updated successfully!")
# else:
#     print("Student not found!")

# # Find student with highest marks
# topper = max(students, key=students.get)

# # Calculate class average
# average = sum(students.values()) / len(students)

# # Display student details
# print("\n------- STUDENT DETAILS -------")
# print("Student Dictionary:", students)
# print("Highest Scoring Student:", topper)
# print("Highest Marks:", students[topper])
# print("Class Average:", average)

# # Accept students enrolled in Python course
# python = set()
# n = int(input("Enter number of students in Python course: "))

# for i in range(n):
#     name = input("Enter student name: ")
#     python.add(name)

# # Accept students enrolled in Power BI course
# powerbi = set()
# n = int(input("\nEnter number of students in Power BI course: "))

# for i in range(n):
#     name = input("Enter student name: ")
#     powerbi.add(name)

# # Perform set operations
# both = python.intersection(powerbi)
# only_python = python.difference(powerbi)
# only_powerbi = powerbi.difference(python)
# atleast_one = python.union(powerbi)

# # Display results
# print("\n------- COURSE ENROLLMENT DETAILS -------")
# print("Students in both courses:", both)
# print("Students only in Python:", only_python)
# print("Students only in Power BI:", only_powerbi)
# print("Students in at least one course:", atleast_one)

