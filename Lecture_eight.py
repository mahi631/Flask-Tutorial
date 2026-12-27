# Creating Class and objects

# class Student:  
#     name = "Karan"
#     age = 27

# s1 = Student()   # Obect (instance) of Class Student
# print(s1.name,s1.age)

# __init__function (Constructor) under class

# class Student:
   
#     college_name = "CC College" #Class Atrribute

#     # Default Constructor
#     def __init__(self):
#         pass


#     # Parameterized Constructor
#     def __init__(self, name , marks):
#         self.name = name  #Object Attribute
#         self.marks = marks
#         print("Adding new student in database.....")

#     # Methods

#     def welcome(self):
#         print("welcome student", self.name)

#     def get_marks(self):
#         return self.marks

# s1 = Student("karan", 89)
# s1.welcome()
# print(s1.get_marks())

# Create student class that's takes name and marks of 3 subjects  as arguments in constructor and then create a method to print average.

# class Student:
#       def __init__(self, name , marks):
#             self.name = name
#             self.marks = marks

#       def calc_avg(self):
#           sum = 0
#           for val in self.marks:
#               sum += val
#           print("Hi", self.name, "your average score is " , sum/3)
              

# s1 = Student("John Don", [89,34,54])
# s1.calc_avg()

# s1.name = "Helloboy"
# s1.calc_avg()

# @staticmethod under class

# class Student:
#       @staticmethod   #Decorator
#       def hello():
#           print("Hello")

# s1 = Student()
# s1.hello()


# OOPs - Abstraction 

# class Car():
#     def __init__(self):
#         self.acc = False
#         self.Clutch = False
#         self.brk = False

#     def start(self):
#         self.Clutch = True
#         self.acc = True 
#         print("Car Started.....")


# car1 = Car()
# car1.start()

# Create Account class with 2 attributes - balance & account no. 
# Create method for debit , credit & printing the balance 

# class Account():


#     def __init__(self, bal, acc):
#       self.balance = bal
#       self.account_no = acc

#      #debit method 
#     def debit(self, amount):
#         self.balance -= amount
#         print("Rs.", amount, "was debited")
#         print("total balance = ", self.get_balance())

#     #  credit method
#     def credit(self, amount):
#        self.balance += amount
#        print("Rs.", amount, "was credited")
#        print("total balance = ", self.get_balance())


#     def get_balance(self):
#        return self.balance 
    
# acc1 = Account(10000, 12345)
# acc1.debit(100)
# acc1.credit(50)





   
   
     

