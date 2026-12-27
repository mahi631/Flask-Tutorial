# Python allows different quote styles so you can include quotation marks or apostrophes inside your text without errors, while triple quotes let you write strings across multiple lines.

# str1 = 'This is a string.'
# str2 = "This is a string."
# str3 = """ This is a string. """

# Seperate the sentence by using \n  
# str1 = "This is a string.\n we are creating it in python."
# print(str1)


# Concetation and lenght calculation in python

# str1 = "Mahesh"
# len1 = len(str1)
# print(len1)


# str2 = "Kumar"
# len2 = len(str2)
# print(len2)


# finalStr = str1 + " " + str2
# len3 = len(finalStr)
# print(finalStr)
# print(len3)

# Finding Index Character
# We can asccess character but not manipulate and modify the character in string in Indexing

# str = "Mahesh Kumar"
# cha = str[7]
# print(cha)
# print(str[8])

# Slicing in Python

# str = "Mahesh Kumar"
# print(str[1:8]) 
# print(str[:5]) # [0:5]
# print(str[5:]) # [5:len(str)]

# Slicing in Python - Negative index

# str = "Apple"
# print(str[-5:-1]) 


# String Function- (endswith())

# str = "I am studying Python"
# print(str.endswith("on"))

# String Function- (capitalize())

# str = "i am studying Python"
# str = str.capitalize()
# print(str)

# String Function- (replace())

# str = "I am studying Python"
# print(str.replace("Python" , "Javascript"))

# String Function- (find())

# str = "I am studying Python"
# print(str.find("Python"))

# String Function- (count())

# str = "I am studying Python"
# print(str.count("n"))


# Write a program to input with user first name & print its lenght

# first_name = input("enter first name :")
# print(len(first_name))

# Write to find the occurrance of "$" in a string

# str = "Kanyakumari $ to Rameshwaram $"
# print(str.count("$"))


# Conditonal Statements 

# light = "green"

# if(light == "red"):
#     print("stop")
# elif(light == "green"):
#     print("go")
# elif("light == yellow"):
#     print("look")


# print("end of code")


# num = 5

# if(num > 6):
#     print("num is greater than 2")
# elif(num > 8):
#     print("num is greater than 4")
# else:
#     print("Num is less than other numbers")

#  indentation means proper spacing

# age = 19

# if(age >= 18):
#     print("can vote")
# else:
#     print("can not vote")

# Conditional Statements

# marks = 73
# marks = int(input("Enter the marks :"))

# if(marks >= 90):
#     grade = "A"
# elif(marks >= 80 and 90 > marks):
#     grade = "B"
# elif(80 > marks and marks >= 70):
#     grade = "C"
# else:
#     grade = "D"
# print(grade)


# age = 34
# Nesting
# if(age >= 18):
#     if(age >= 80):
#         print("cannot drive")
#     else:
#         print("can drive")
# else:
#     print("cannot drive")

# Write  a progrsm to check if a number entered by the us is odd or even

# num = int(input("Enter the number :"))

# if(num % 2 == 0):
#     print("Number enter by us even")
# else:
#     print("Number enter by us odd")


# write a program to find the greatet of 3 numbers entered the user

# num1 =  int(input("enter first number :"))
# num2 =  int(input("enter second number :"))
# num3 =  int(input("enter third number :"))

# if(num1 >= num2 and num1 >= num3):
#     print("the greatest number is :", num1)
# elif(num2 >= num3 ):
#     print("the greatest number is :", num2)
# else:
#     print("the greatest number is :", num3)


# write a program to check if a number is a multiple of 7 or not

number  = int(input("enter you number :"))

if(number % 7 == 0):
    print("enter numbe is multiple of 7")
else:
     print("enter numbe is not  multiple")







