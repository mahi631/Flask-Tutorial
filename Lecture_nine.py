# Delete the Attribute 

# class Student:
#     def __init__(self, name):
#         self.name = name

# s1 = Student("Mahesh")
# print(s1.name)

# del s1.name
# print(s1.name)


# public class

# class Account:
#     def __init__(self, acc_no, _acc_pass):
#         self.acc_no = acc_no
#         self._acc_pass = _acc_pass

#     def reset_pass(self):
#         print(self._acc_pass)


# acc1 = Account("1234", "abcd")

# print(acc1.acc_no)
# print(acc1.reset_pass())


# Private class
# class Person:
#     __name = "anonymous"    # Private attribute  - start with double underscore

#     def __hello(self): # private method- start with double underscore
#         print("hello person")

#     def welcome(self):  # Public Attribute 
#         self.__hello()

# p1 = Person()

# print(p1.welcome())

# Inheritance

# Single Inheritance
# class Car:
#     color  = "Black & White"
#     @staticmethod
#     def start():
#         print("car started.....")

#     @staticmethod
#     def stop():
#         print("car stopped.")

# class ToyotaCar(Car):
#     def __init__(self , name):
#         self.name = name

# car1 = ToyotaCar("Fortuner")
# car2 = ToyotaCar("Century")

# print(car1.color)
# print(car1.start())


# Multi-level inheritance

# class Car:
#     @staticmethod
#     def start():
#         print("car started.....")

#     @staticmethod
#     def stop():
#         print("car stopped.")

# class ToyotaCar(Car):
#     def __init__(self , brand):
#         self.brand = brand

# class Fortuner(ToyotaCar):
#     def __init__(self, type):
#          self.type = type

# car1 = Fortuner("diesel")
# print(car1.start())


# Multiple Inheritance

# class A:
#     varA = "Welcome to the class A"
# class B:
#     varB = "Welcome to the class B"
# class C(A, B):
#     varC = "Welcome to the class C"

# c1 = C()

# print(c1.varA)
# print(c1.varB)
# print(c1.varC)

# Super() Method

# class Car:
#     def __init__(self, type):
#         self.type = type

#     @staticmethod
#     def start():
#         print("car started...")

#     @staticmethod
#     def stop():
#         print("car stopped.")

# class ToyotaCar(Car):
#     def __init__(self, name, type):
#         super().__init__(type)
#         self.name = name
#         super().start()


# car1 = ToyotaCar("Toyota bZ", "Electric")
# print(car1 , type)


# Class method 

# class Person:
#     name = "anonymous"

#     # def ChangeName(self, name):
#     #      self.__class__.name = "John"

#     @classmethod
#     def ChangeName(cls, name):
#         cls.name = name

# p1 = Person()
# p1.ChangeName("john cena")
# print(p1.name)
# print(Person.name)



#Property

# class Student:
#     def __init__(self , phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math

#     @property
#     def percentage(self):
#         return str((self.phy + self.chem + self.math) / 3) + "%"

# stu1 = Student(98,97,99)
# print(stu1.percentage)

# stu1.phy = 86
# print(stu1.percentage)



# Operator Overloading

# print(1 + 2) #3
# print(type(1))

# print("Mahesh" + "Kumar") #Concatenate 
# print(type("Mahesh"))

# print([1,2,3] + [4,5,6]) #merge
# print(type([1,2,3]))

# Polymorphism : Operator overloading and dunder functions

# class Complex:
#     def __init__(self, real, img):
#         self.real = real
#         self.img = img

#     def showNumber(self):
#         print(self.real,"i +", self.img,"j")

#     def __add__(self, num2):
#         newReal = self.real + num2.real
#         newImg  = self.img  + num2.img
#         return Complex(newReal, newImg)

#     def __sub__(self, num2):
#         newReal = self.real - num2.real
#         newImg  = self.img  - num2.img
#         return Complex(newReal, newImg)

# num1 = Complex(1, 3)
# num1.showNumber()

# num2 = Complex(5, 6)
# num2.showNumber()

# num3 = num1 - num2
# num3.showNumber()



# 

# class Circle:
#     def __init__(self , radius):
#         self.radius = radius

#     def area(self):
#         return (22/7) * self.radius ** 2

#     def perimeter(self):
#         return 2 * (22/7) * self.radius

# c1 = Circle(21)
# print(c1.area())
# print(c1.perimeter())

#

# class Employee:
#     def __init__(self, role , department, salary):
#         self.role = role
#         self.department = department
#         self.salary = salary

#     def showDetails(self):
#         print("role =", self.role)
#         print("department =", self.department)
#         print("salary =", self.salary)


# class Engineer(Employee):
#     def __init__(self, name , age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer", "IT", "80,000")



# enng1 = Engineer("Nobita", 30)
# enng1.showDetails()


class Order:
    def __init__(self , item , price):
        self.item = item
        self.price = price

    def __gt__(self, odr2):   #greater than dunder function 
        return self.price > odr2.price

    # def __lt__(self, odr2):   #less than dunder function 
    #    return self.price < odr2.price

odr1 = Order("chips", 25)
odr2 = Order("Tee", 15)

# odr1 = Order("chips", 25)
# odr2 = Order("Tee", 35)

print(odr1 > odr2) #True
# print(odr1 < odr2) 






    