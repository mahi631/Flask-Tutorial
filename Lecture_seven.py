# Input/Output (I/O) in Python

# f = open("demo.txt","r")
# # data = f.read() #reads entire files
# line1 = f.readline()  #read one line at a time
# print(line1)

# line2 = f.readline()  #read one line at a time
# print(line2)
# print(type(line1))
# f.close()

# Writing to file

# f = open("demo.txt","w")
# f.write("After learning python i'm playing to learn their framwork.") #Overwrite the entire file

# f = open("demo.txt","a") #adds to the file
# f.write("then fastapi")

# f = open("demo.txt","a") #adds to the file
# f.write("\n then sql")

# f = open("sample.txt", "w") 
# f = open("sample.txt", "a")

# r+ used for both reading and overwrite of existing 
# f = open("demo.txt", "r+")
# f.write("xyz")
# print(f.read())

# w+ truncate(delete) the file
# f = open("demo.txt", "w+")
# print(f.read())
# f.write("abc")

# not print but overrite with write value
# f = open("demo.txt", "a+")
# print(f.read())
# f.write("abc")

# f.close()


# With Syntax  and in with syntax f.close() not compulsory as "with" file will automatically close 

# with open("demo.txt", "r") as f :
#     data = f.read()
#     print(data)

# with open("demo.txt", "w") as f:
#     f.write("new data 123")
    

# Deleting a file

# import os

# os.remove("sample.txt")

# Write a new file "Practice.txt" using python . add the following data in it.
# Hi everyone
# we are learning file I/O
# using Python
# i like programming in python

# Solution
# f = open("Practice.txt", "w")
# data = f.write("Hi everyone\nwe are learning file I/O\nusing python\ni like programming in python")
# print(data)

# Write a program that replaces all occurrances if "python" with "java" in above file
# f = open("Practice.txt", "r")
# data = f.read()
# new_data = data.replace("python", "java")
# print(new_data)
# f.close()

# f = open("Practice.txt", "w")
# data1 = f.write(new_data)
# f.close()

# search if the word "learning" exist in the file or not
# def checking_word():
#    word = "learning"
#    with open("Practice.txt", "r") as f:
#      data = f.read()
#      if(word in data):
#       print("Found")
#      else:
#       print("not found")

# checking_word()

# Write a function to find in which line of the file does the word "leaning" occur first.
# print -1 if not found

# def check_line():
#   word = "learning"
#   data = True
#   line_no = 1
#   with open("Practice.txt", "r") as f:
#       while data:
#         data = f.readline()
#         if(word in data):
#          return line_no
#         line_no +=1 
#   return - 1

# print(check_line())

# From a file contaning numbers separared by  comma, print the count of even numbers
count = 0
with open("NumbersFile.txt", "r") as f:
    data = f.read()
    for eachnum in data.split(","):
       if int(eachnum) % 2 == 0:
         count += 1
print(count)


    