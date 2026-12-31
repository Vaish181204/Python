# OOP - Object Oriented Programming
#       => it is used to solve a Real world problems
#       => Class & Objects
#       => class is a blueprint that holds all of the Data for the object
#       => object it is an instance of class

class aadhar:
    name = 'Vaishnavi Chogale'
    DOB = '18-12-2004'
    address = 'Pune'
    AadharNo = 12345

# print('Xerox 1 (Object 1)')
# xerox1 = aadhar()
# print(xerox1.name)
# print(xerox1.DOB)
# print(xerox1.address)
# print(xerox1.AadharNo)

# print('\nXerox 2 (Object 2)')
# xerox2 = aadhar()
# print(xerox2.name)
# print(xerox2.DOB)
# print(xerox2.address)
# print(xerox2.AadharNo)

# obj1 = aadhar()
# print(obj1.name)
# aadhar.name = 'Vaishnavi Vinod Chogale'
# print(obj1.name)
# obj2 = aadhar()
# print(obj2.name)




# class CET:
#     name = 'CET'    # class attributes => shared among classes
#     State = 'Maharashtra'
#     subject = 'PCM'

#     def __init__(self,name,mail,pn,dob,clg):
#         self.name = name        #iNSTANCE ATTRIBUTES
#         self.mail = mail
#         self.pn = pn
#         self.dob = dob
#         self.clg = clg

#     def info(self):
#         print(f'Name : {self.name}')
#         print(f'Mail Id : {self.mail}')
#         print(f'Phone Number : {self.pn}')
#         print(f'DOB : {self.dob}')
#         print(f'College Name : {self.clg}')

# form1 = CET('Rahul','rahul1@gmail.com',15454612348,'06-06-2004','Zeal')
# form1.info()
# print()
# form2 = CET('Sakshi','sakshi2@gmail.com',56561189889,'08-08-2010','Zeal')
# form2.info()

# instance attribute => differ from obj to obj
# constructor => initilize value the instance attribute 
#             => atomatically calls objects 


# class CET:
#     name = 'CET'    # class attributes => shared among classes
#     State = 'Maharashtra'
#     subject = 'PCM'

#     count = 0   

#     def __init__(self,name,mail,pn,dob,clg):
#         CET.count+=1

#         self.name = name        #iNSTANCE ATTRIBUTES
#         self.mail = mail
#         self.pn = pn
#         self.dob = dob
#         self.clg = clg
#         print(f'Form {CET.count} Created')

#     def info(self):
#         print(f'Name : {self.name}')
#         print(f'Mail Id : {self.mail}')
#         print(f'Phone Number : {self.pn}')
#         print(f'DOB : {self.dob}')
#         print(f'College Name : {self.clg}')

# form1 = CET('Rahul','rahul1@gmail.com',15454612348,'06-06-2004','Zeal')
# form1.info()
# print()
# form2 = CET('Sakshi','sakshi2@gmail.com',56561189889,'08-08-2010','Zeal')
# form2.info()


# CReate an Employee Management System
# attr => Company Name, Since, Location, Emp id, emp name, designation, salaray, doj, mob, mailID
# meth => info(), bonus 5%, updation

# class company:
#     cName = 'TATA PVT'
#     est = 2004
#     Location = 'Pune'

#     def __init__(self,empId,empName,mob,mId,doj,empDesig,empSal):
#         self.empId = empId
#         self.empName = empName
#         self.mob = mob
#         self.mId = mId
#         self.doj = doj
#         self.empDesig = empDesig
#         self.empSal = empSal

#     def info(self):
#         print(f'Employee ID : {self.empId}')
#         print(f'Employee Name : {self.empName}')
#         print(f'Mobile Number : {self.mob}')
#         print(f'Mail ID : {self.mId}')
#         print(f'Date of Joining : {self.doj}')
#         print(f'Employee Designation : {self.empDesig}')
#         print(f'Employee Salary : {self.empSal}')

#     def bonus(self):
#         print(f'Bonus Salary of {self.empName} is {self.empSal*0.05}')

#     def update(self,empName,mob,mId):
#         self.empName = empName
#         self.mob = mob
#         self.mId = mId


# emp1 = company(101,'Vaish',165498664,'vaish@gmail.com',3-12-2019,'Manager',567800)
# emp1.info()
# emp1.bonus()
# # emp1.update()
        
        