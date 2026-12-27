# Dictionaries in Python

# info = {
#     "name":"Mahesh",
#     "subjects":["Python", "Fastapi"],
#     "topics" : ("Dict", "Sets"),
#     "age": 36,
#     "is_adult": True,
#     12.98 : 94.4
# }

# print(info)
# print(type(info))

# Assignment in Dictionaries 

# info["age"] = 35
# print(info)

# Adding key and value in Dictionaries
# info["Surname"] = "Kumar"
# print(info)


# Null Dictionaries

# null_dict = {}
# print(null_dict)

# Nested Dictionaries

# student = {
#     "name":"Abhi",
#     "subjects":{
#         "phy":97,
#         "chem":98,
#         "math":95
#     }
# }

# Nested Dictionaries - Example
# print(student["subjects"]["phy"])


# Dictionary Methods 
# print(student.keys()) # Keys method
# print(len(list(student.keys()))) #Type casting in Dictionary Method 
# print(student.values()) # values method
# print(student.items()) # items method
# print(student.get("keys")) # get("keys") method
# student.update({"city" : "Chandigarh"}) # Update method
# print(student)

# Set in Python

# collection = {1,4,5,8,7,"Hello", "World", 4 }
# print(collection) # Duplicate value is ignored in set as well as it can show unordered in print
# print(type(collection))
# print(len(collection)) #total number of items

collection  = set() # empty set, syntax

# collection.add(2)# Add Method in set
# collection.add(5)#Add Method in set
# collection.add(2)#Add Method in set

# collection.remove(5)#remove Method in set
# collection.clear()#Clear Method in set
# collection  = {"Hello", "World", "Done"}
# collection.pop()#pop Method in set
# print(type(collection))
# print(collection)
# print(len(collection))

# set1 = {1,4,6}
# set2 = {2,5,6}

# print(set1.union(set2))  #{1, 2, 3, 4} # union method in set
# print(set1)
# print(set2)

# print(set1.intersection(set2))  #{1, 2, 3, 4} # intersection method in set
# print(set1)
# print(set2)

# Write a program to store following word meanings in a python dictionary 

# table : "a piece of furniture", "list of facts & figures"
# cat : "a small animal"


# details = {
#     "table":["a piece of furniture", "list of facts & figures"],
#     "cat": "a small animal"
# }

# print(details)
# print(type(details))


# You are given a list of subjects for students. Assume one classroom is required for 1 subject. how many classrooms are needed by all students 

# "Python", "Java", "C++", "Python", "Javascript"
# "Java", "Python", "Java", "C++", "C"


# subject = {"Python", "Java", "C++", "Python", "Javascript"
# "Java", "Python", "Java", "C++", "C"
# }

# print(subject)
# print(len(subject))


# Write a program to enter marks of 3 subjects from the user and store them in a dictionary . stsrt with an empty dictionary & add one - by- one .
# use subject name key and marks as value

# marks = {}
# a = input("Enter English marks :")
# marks.update({"English " : a})
# b = input("Enter Russian  marks :")
# marks.update({"Russain " : b})
# c = input("Enter German  marks :")
# marks.update({"German " : c})
# print(marks)



# figure out the way to store 9 and 9.0 as separate valuein the set ( you can take the help of buit - in data types)

# first Solution
# setValue = {
#     ("int", 9),
#     ("float",9.0)
# }


#   2nd Solution 
setValue = {"9",9.0}

print(setValue)






