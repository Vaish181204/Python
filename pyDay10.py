# # class bankaccount:
# #     bank_name = 'SBI'
# #     branch = 'Narhe'

# #     def __init__(self,name,accNo,balance):
# #         self.name = name    #public
# #         self._accNo = accNo     #protected
# #         self.__balance = balance      #private

# #     def balance_check(self):
# #         print(f'Current Balance : {self.__balance}')

# # c1 = bankaccount('Ranchodas Chanchad',66434736419895,45000)
# # print(c1.name)
# # print(c1._accNo)
# # # print(c1.__balance)

# # c1.balance_check()

# # #Write a method to deposit money 
# # #Write a method to withdrawn money

# # class bankaccount:
# #     bank_name = 'BOI'
# #     branch = 'Manikbaug'

# #     def __init__(self, name, accNo, balance):
# #         self.name = name
# #         self._accNo = accNo
# #         self.__balance = balance

# #     def balance_check(self):
# #         print(f'Current Balance: {self.__balance}')

# #     def deposit(self, amount):
# #         if amount > 0:
# #             self.__balance += amount
# #             print(f'Amount deposited: {amount}')
# #             print(f'Updated Balance: {self.__balance}')
# #         else:
# #             print('Enter a valid amount')

# #     def withdraw(self, amount):
# #         if amount <= 0:
# #             print('Enter a valid amount')
# #         elif amount > self.__balance:
# #             print('Insufficient Balance')
# #         else:
# #             self.__balance -= amount
# #             print(f'Amount withdrawn: {amount}')
# #             print(f'Remaining Balance: {self.__balance}')

# # acc1 = bankaccount('Vaishnavi', 12345, 5000)

# # acc1.balance_check()
# # acc1.deposit(2000)
# # acc1.withdraw(1000)
# # acc1.balance_check()

# # Lab 1: Employee Management System
# # Create an Employee class with the following attributes:
# # - Employee ID
# # - Employee Name
# # - Department
# # - Basic Salary
# # Requirements:
# # 1. Create a constructor to initialize employee details.
# # 2. Create a method to calculate HRA (20% of Basic Salary) and DA (10% of Basic Salary).
# # 3. Create a method to calculate Gross Salary.
# # 4. Create a method to display complete employee details.

# class Employee:

#     def __init__(self, emp_id, emp_name, department, basic_salary):
#         self.emp_id = emp_id
#         self.emp_name = emp_name
#         self.department = department
#         self.basic_salary = basic_salary

#     def calculate_hra_da(self):
#         self.hra = self.basic_salary * 0.20
#         self.da = self.basic_salary * 0.10

#     def gross_salary(self):
#         self.calculate_hra_da()
#         self.gross = self.basic_salary + self.hra + self.da
#         return self.gross

#     def display(self):
#         self.calculate_hra_da()

#         print("\n----- Employee Details -----")
#         print("Employee ID:", self.emp_id)
#         print("Employee Name:", self.emp_name)
#         print("Department:", self.department)
#         print("Basic Salary:", self.basic_salary)
#         print("HRA (20%):", self.hra)
#         print("DA (10%):", self.da)
#         print("Gross Salary:", self.gross_salary())

# emp1 = Employee(101, "Vaishnavi", "AIML", 30000)
# emp1.display()

# # Lab 2: Student Result Management Using Encapsulation
# # Create a Student class with the following private attributes:
# # - Student Name
# # - Roll Number
# # - Marks
# # Requirements:
# # 1. Use private variables to store student information.
# # 2. Create getter methods to retrieve student details.
# # 3. Create setter methods to update student marks.
# # 4. Ensure that marks can only be updated if they are between 0 and 100.
# # 5. Create a method to calculate grades based on marks:
# #    - 90 and above: A+
# #    - 75–89: A
# #    - 60–74: B
# #    - 40–59: C
# #    - Below 40: Fail

# class Student:

#     def __init__(self, name, roll_no, marks):
#         self.__name = name
#         self.__roll_no = roll_no
#         self.__marks = 0
#         self.set_marks(marks)

#     def get_name(self):
#         return self.__name

#     def get_roll_no(self):
#         return self.__roll_no

#     def get_marks(self):
#         return self.__marks

#     def set_marks(self, marks):
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             print("Marks updated successfully!")
#         else:
#             print("Invalid marks! Enter marks between 0 and 100.")

#     def calculate_grade(self):
#         if self.__marks >= 90:
#             return "A+"
#         elif self.__marks >= 75:
#             return "A"
#         elif self.__marks >= 60:
#             return "B"
#         elif self.__marks >= 40:
#             return "C"
#         else:
#             return "Fail"

#     def display(self):
#         print("\n----- Student Details -----")
#         print("Student Name:", self.get_name())
#         print("Roll Number:", self.get_roll_no())
#         print("Marks:", self.get_marks())
#         print("Grade:", self.calculate_grade())

# s1 = Student("Vaishnavi", 101, 85)
# s1.display()
# s1.set_marks(95)
# s1.display()

# # Lab 3: Bank Account System Using Encapsulation
# # Create a BankAccount class with the following attributes:
# # - Account Holder Name
# # - Account Number
# # - Private Balance
# # Requirements:
# # 1. Initialize account details using a constructor.
# # 2. Create a deposit() method to add money.
# # 3. Create a withdraw() method to withdraw money.
# # 4. Create a check_balance() method to display the available balance.
# # 5. Prevent direct access to the private balance variable.
# # 6. Display an appropriate message if the withdrawal amount exceeds the available balance.

# class BankAccount:

#     def __init__(self, name, acc_no, balance):
#         self.name = name
#         self.acc_no = acc_no
#         self.__balance = balance  # Private variable

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print("Amount deposited successfully!")
#         else:
#             print("Enter a valid amount.")

#     def withdraw(self, amount):
#         if amount <= 0:
#             print("Enter a valid amount.")
#         elif amount > self.__balance:
#             print("Insufficient Balance!")
#         else:
#             self.__balance -= amount
#             print("Amount withdrawn successfully!")

#     def check_balance(self):
#         print("Available Balance:", self.__balance)

# acc1 = BankAccount("Vaishnavi", 123456, 5000)
# print("Account Holder:", acc1.name)
# print("Account Number:", acc1.acc_no)
# acc1.check_balance()
# acc1.deposit(2000)
# acc1.withdraw(1000)
# acc1.check_balance()
# acc1.withdraw(10000)

# # Lab 4: Vehicle Management System Using Inheritance
# # Create a parent class named Vehicle with the following attributes:
# # - Brand
# # - Model
# # - Manufacturing Year
# # Create two child classes:
# #     Car
# #     - Number of Doors
# #     - Fuel Type
# #     Bike
# #     - Engine Capacity
# #     - Bike Type
# # Requirements:
# # 1. Initialize common attributes using the parent class constructor.
# # 2. Use inheritance to access parent class attributes and methods.
# # 3. Create separate methods in both child classes to display their specific details.
# # 4. Create objects of both child classes and display complete vehicle information.


# class Vehicle:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year

#     def display_vehicle(self):
#         print("Brand:", self.brand)
#         print("Model:", self.model)
#         print("Manufacturing Year:", self.year)


# class Car(Vehicle):
#     def __init__(self, brand, model, year, doors, fuel_type):
#         super().__init__(brand, model, year)
#         self.doors = doors
#         self.fuel_type = fuel_type

#     def display_car(self):
#         print("\n----- Car Details -----")
#         self.display_vehicle()
#         print("Number of Doors:", self.doors)
#         print("Fuel Type:", self.fuel_type)


# class Bike(Vehicle):
#     def __init__(self, brand, model, year, engine_capacity, bike_type):
#         super().__init__(brand, model, year)
#         self.engine_capacity = engine_capacity
#         self.bike_type = bike_type

#     def display_bike(self):
#         print("\n----- Bike Details -----")
#         self.display_vehicle()
#         print("Engine Capacity:", self.engine_capacity, "cc")
#         print("Bike Type:", self.bike_type)

# c1 = Car("Hyundai", "Creta", 2024, 4, "Petrol")
# b1 = Bike("Royal Enfield", "Classic 350", 2023, 350, "Cruiser")
# c1.display_car()
# b1.display_bike()

# Lab 5: Employee Salary Management Using Multilevel Inheritance and Encapsulation
# Create a class structure using multilevel inheritance.

# Class 1: Person
# - Name
# - Age
# - Contact Number
# Class 2: Employee (Inherits Person)
# - Employee ID
# - Department
# Class 3: Salary (Inherits Employee)
# - Private Basic Salary
# - HRA (20% of Basic Salary)
# - DA (10% of Basic Salary)
# - PF (12% of Basic Salary)


# class Person:
#     def __init__(self, name, age, contact):
#         self.name = name
#         self.age = age
#         self.contact = contact


# class Employee(Person):
#     def __init__(self, name, age, contact, emp_id, department):
#         super().__init__(name, age, contact)
#         self.emp_id = emp_id
#         self.department = department


# class Salary(Employee):
#     def __init__(self, name, age, contact, emp_id, department, basic_salary):
#         super().__init__(name, age, contact, emp_id, department)
#         self.__basic_salary = basic_salary  # Private variable

#     def calculate_salary(self):
#         hra = self.__basic_salary * 0.20
#         da = self.__basic_salary * 0.10
#         pf = self.__basic_salary * 0.12

#         gross_salary = self.__basic_salary + hra + da
#         net_salary = gross_salary - pf

#         return hra, da, pf, gross_salary, net_salary

#     def get_basic_salary(self):
#         return self.__basic_salary

#     def display(self):
#         hra, da, pf, gross, net = self.calculate_salary()

#         print("\n----- Employee Salary Details -----")
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Contact Number:", self.contact)
#         print("Employee ID:", self.emp_id)
#         print("Department:", self.department)
#         print("Basic Salary:", self.get_basic_salary())
#         print("HRA (20%):", hra)
#         print("DA (10%):", da)
#         print("PF (12%):", pf)
#         print("Gross Salary:", gross)
#         print("Net Salary:", net)

# emp1 = Salary("Vaishnavi", 21, 9876543210, 101, "AIML", 30000)
# emp1.display()
