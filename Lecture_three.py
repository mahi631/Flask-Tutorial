# List in Python

# marks = [43, 64, 66, 87, 34, 98]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(len(marks))

# student = ["Abhi", 98.4 , 18 , "Punjab"]
# print(student[0])
# student[0] = "Ashish"
# print(student)

# List Slicing

# marks = [98, 56, 45, 87, 34]
# print(marks[1:4])
# print(marks[:4])
# print(marks[1:])
# print(marks[-3:-1])

# List Method 

# List = [2, 1, 3]
# List.append(4)   #append method
# print(List)

# List = [2, 1, 3]
# List.sort()  #sort method
# print(List)

# List = [2, 1, 3]
# List.sort(reverse = True)  # sort in descending order 
# print(List)  


# List = [2, 1, 3]
# List.reverse()  #reverse method in  list
# print(List)

# List = [2, 1, 3]
# List.insert(1 , 5)  #insert method in list
# print(List)


# List = [2, 1, 3]
# List.remove(1)  #remove method
# print(List)


# List = [2, 1, 3]
# List.pop(2)  #pop method
# print(List)

# Tuple in Python

# tup = (2,9,4,7,8)
# print(tup)
# print(type(tup))

# Indexing in Tuples

# tup = (2,9,4,7,8)
# print(tup[2:3])

# Tuple Method

# tup = (1, 2, 3, 4, 2 , 2)
# print(tup.count(2))


# write a program to ask the user to enter names of their 3 movies & store them in a list
# movie_list = []
# movie_list.append(input("Enter first movie name  :"))
# movie_list.append(input("Enter Second movie name :"))
# movie_list.append(input("Enter third movie name  :"))
# print(movie_list)

# Write a program to check if a list contains a palindrome of elements (Hint : use copy() method)
#  [1,2,3,2,1]     [1, "abc", "abc", 1]

# list1 = [1, 2 , 3]
# copy_list1 = list1.copy()
# copy_list1.reverse()

# if(copy_list1 == list1):
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# Write a program to count the number of students with the "A" grade in the following tuple. 
# ("C", "D", "A", "A", "B", "B", "A")

# student_tup = ("C", "D", "A", "A", "B", "B", "A")
# print(student_tup.count("A"))

# Write a program to store these ["C", "D", "A", "A", "B", "B", "A"] value in list & sort them from "A" to "D"

grade_list = ["C", "D", "A", "A", "B", "B", "A"]
grade_list.sort()
print(grade_list)
   










