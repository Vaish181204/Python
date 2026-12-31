# class car:
#     car_company = 'TATA'
#     tyre = 4
#     engine1 = 'Petrol'
#     engine2 = 'Diesel'
#     engine3 = 'CNG'
#     engine4 = 'Hybrid'
#     engine5 = 'Electric'
#     enginetype1 = 'Manual'
#     enginetype2 = 'Automatic'
#     steering = 1

#     def __init__(self,color,car_name):
#         self.color = color
#         self.car_name = car_name

#     def honk(self):
#         print('Car Honks')

#     def brakes(self):
#         print('Car applies brakes')

#     def drive(self):
#         print('Car drives')

#     def starts(self):
#         print('Car starts')

# car1 = car('blue', 'Harrier')
# print(car1.tyre)
# print(car1.steering)
# print(car1.engine2)
# car1.starts()
# car1.brakes()
# car1.drive()
# car1.honk()


# 3 types of method
# => normal method => have to pass a reference to the current object i.e. self
# => class method => in this methd we pass reference to the class i.e. cls (keyword)
#                 => @class method decoratoris written for class method
# static method => no refernce requried
#               => can be called using both class or method
#               => method inside class that does not operate on an instance (self) or class itself (cls)
#               => @staticmethod decorator
#               => behaves like standalone utility function
#               => placed inside class for logical organizatio

# class company:
#     company_name = 'TATA'
#     since = 1970

#     @staticmethod
#     def about():
#         print('Company is very good commapny, has many people, many people work here')

#     def companny_details(self):
#         print(f'Company Name : {self.company_name}')
#         print(f'Company Since : {self.since}')

#     @classmethod
#     def change_name(cls,new_name):
#         cls.company_name = new_name

# emp1 = company()
# print(emp1.company_name)
# company.change_name('New TATA PVT')
# print(emp1.company_name)

# Inheritance

# class parent:       #parent/base
#     a = 10

# class child(parent):        #child/derived
#     z = 'Hellooo'

# obj = child()
# print(obj.a)

# obj2 = parent()     # parent cannot interit child
# print(obj2.z)

#Single Interitence => in which there is single parent class and child class

# class vehicle:
#     def start(self):
#         print('Vehicle starts')

#     def stops(self):
#         print('Vehicle stops')

# class car(vehicle):
#     def drives(self):
#         print('Car is driving')

# car1 = car()
# car1.start()
# car1.drives()
# car1.stops()

# Multiple Inheritance => where a child inherit from multiple paent class
#                           is called a multiple inheritance

# class father:
#     fhair = 'Black'
#     fheight = 'tall'
#     fbody_type = 'lean'

#     def running(self):
#         print('Runs fast')

# class mother:
#     mhair = 'Brown'
#     mheight = 'Medium'
#     mbody_type = 'Medium'

#     def voice(self):
#         print('Sings sweetly')

# class child(father,mother):
#     def playing(self):
#         print('Plays a lot with each other')

# child1 = child()
# print(child1.fhair)
# print(child1.fheight)
# print(child1.mbody_type)
# child1.voice()


# Multilevel Inheritance => its a chain in which parent class is inherited by child class
#                        => again that child class is inherited by another child class
#                        => forming a chain

# class grandpa:
#     def property(self):
#         print('100 Acres')

# class papa(grandpa):
#     def business(self):
#         print('10 CR turnover business')

# class son(papa):
#     def education(self):
#         print('Studying')

# s1 = son()
# s1.property()
# s1.business()
# s1.education()

# Use of "super" keyword

# class company:
#     cName = 'VVC'
#     since = 2004

#     def __init__(self,eId,eName,desig):
#         self.eId = eId
#         self.eName = eName
#         self.desig = desig

#     def display(self):
#         print('Helllooo I am Parent Class!!!')

# class vip(company):
#     def __init__(self, eId, eName, desig,vip_no):
#         super().__init__(eId, eName, desig)
#         self.vip_no = vip_no

#     def info(self):
#         print(f'VIP ID : {self.vip_no}')
#         print(f'Employee ID : {self.eId}') 
#         print(f'Employee Name : {self.eName}')
#         print(f'Designation : {self.desig}')

#     def demo(self):
#         print(f'Parent Class attribute : {super().cName}')
#         print(f'Parent Class attribute : {super().eId}')    #Error => super obj has no attribute eId(instance attribute)

# vip1 = vip(101, 'Vini', 'Senior Manager', 'V101')
# # vip1.display()
# # vip1.info()
# vip1.demo()

# Hierarchical Inheritance => parent class inherited by multiple child class 

# class vehicle:
#     def starts(self):
#         print('Vehilce starts...')

#     def stops(self):
#         print('Vehicle stops...')

# class car(vehicle):
#     pass

# class bike(vehicle):
#     pass

# class truck(vehicle):
#     pass

# Method overloading => method with same name with different parameters in same class

# class operations:
#     def add(a,b):
#         return a+b

#     def add(a,b,c):
#         return a+b+c

#     def add(a,b,c):
#         return a+b+c

# Method overiding => same method name in different classes

# class payment:
#     def pay(self):
#         print('Money paid')

# class upi(payment):
#     def pay(self):
#         print('paid by upi')     

# Encapsulation => method in which we bundle whole data into a single unit called class
#               => while controlling how the data will be accessed & modified
#               => attributes could be, public, protected, private
#               => public => can be accessed by anyone
#               => protected => so attribute should have '_' at first, its not fully protected
#               => private => it is kept private with help of name managing attribute should have '__' at first

# class bank:
#     def __init__(self,name,IFSC,balance):
#         self.name = name
#         self._IFSC = IFSC
#         self.__balance = balance

# c1 = bank('Rohan', 'HGFD65613556', 45000)
# print(c1.name)
# print(c1._IFSC)
# # print(c1.__balance)
# print(c1._bank__balance)
# c1._bank__balance -= 45000
# print(c1._bank__balance)
        
    
