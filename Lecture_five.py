# While Loop

# count = 1  # iterator

# while count <= 5:                 # # iteration
#     print("Hello! World"
#     count += 1


# i = 1

# while i <= 100:
#     print("Python Language")
#     i += 1
# # print(i)


#Print number 1 to 10

# num = 1
# while num <= 10:
#    print(num)
#    num += 1

# print("Loop Ended")


# #Print number 10 to 1

# num = 10
# while num >= 1:
#    print(num)
#    num -= 1

# print("Loop Ended")


#Print number 1 to 100

# num = 1
# while num <= 100:
#    print(num)
#    num += 1

# print("Loop Ended")



#Print number 10 to 1

# num = 100
# while num >= 1:
#    print(num)
#    num -= 1

# print("Loop Ended")



#Print the multiplication of table of a number n.

# intvalue = int(input("enter number :"))
# num = 1
# while num <= 10:
#    print(intvalue * num)
#    num += 1
# print("Loop Ended")

# Print the elements of the following list using a loop.
# [1, 4, 9, 16, 25,  36 , 49, 64, 81, 100]

# list_Value  = [1, 4, 9, 16, 25,  36 , 49, 64, 81, 100]
# index = 0
# while index < len(list_Value):
#     print(list_Value[index]) # index[0], index[1].....
#     index +=1

# Search for a number x in this tuple using loop.
# (1, 4, 9, 16, 25,  36 , 49, 64, 81, 100)

# nums = (1, 4, 9, 16, 25,  36 , 49, 64, 81, 100)

# x = 49
# index = 0   # initilization 
# while index < len(nums):
#    if(nums[index] == x):
#     print("FOUND at index :", index)
#    else:
#      print("Still finding")
#    index +=1


# Break keyword  in Python

# i = 1
# while i <= 5:
#     print(i)
#     if(i == 3):
#      break
#     i += 1
# print("End of Loop")


#continue keyword  in Python
# i = 0
# while i <= 5:
#     if(i == 3):
#      i += 1
#      continue # skip in current iteration
#     print(i)
#     i += 1

# Print ODD number 1 to 10 using continue keyword
# i = 1
# while i <= 10:
#     if(i % 2 == 0):
#      i += 1
#      continue # skip in current iteration
#     print(i)
#     i += 1


# Print even number 1 to 10 using continue keyword
# i = 1
# while i <= 10:
#     if(i % 2 != 0):
#      i += 1
#      continue # skip in current iteration
#     print(i)
#     i += 1


# For loop in Python

# numbers_list = [1,5,6,8,9,3]  #list
# tup = ("apple", "orange", "banana") #Tuple
# str = "Mahesh" # String

# for cha in str:
#     print(cha)


# for loop using break keyword
 
# str1 = "Maurya"

# for ch in str1:
#     if(ch == "y"):
#         print("Y Found")
#         break
#     print(ch)


# Print the elements of the following list using a for loop
# [1, 4, 16, 25, 36, 49, 64, 81, 100]

# listvalue  = [1, 4, 16, 25, 36, 49, 64, 81, 100]

# for el in listvalue:
#      print(el)


#  Search for a number x in this tuple using a for loop
# (1, 4, 16, 25, 36, 49, 64, 81, 100)

# nums =  (1, 4, 16, 25, 36, 49, 64, 81, 100, 64)

# x = 64

# idx = 0
# for val in nums:
#      if(val == x):
#           print("Found at index :", idx)
#           break
#      idx += 1

# range() function

# example

# seq = range(5) #range(stop)
# # print(seq) # range(0, 5)
# for i in seq:
#     print(i)

# for i in range (2 , 10):  #(start , stop)
#  print(i)


# for i in range (2 , 10 , 2):  #(start , stop , step)
#  print(i)

# Print 1 to 50 even number using range() function

# for i in range(2 , 50 , 2): # (start , stop , step)
#  print(i)


# Print 1 to 50  odd number using range() function

# for i in range(1 , 50 , 2): # (start , stop , step)
#  print(i)


#Print the  number from 1 to 100 using range() function

# for i in range(1 , 101): # (start , stop)
#   print(i)


#Print the  number from 100 to 1 using using range() function
# for val in range(100, 0 , -1):
#      print(val)
     
#Print the multiplication table of a number using for loop function and while loop and range() function

# By range() function solution
# n  = int(input("enter number :"))

# for val in range (1 , 11):
#  print(n * val)


# By while loop


# num = int(input("enter number :"))
# i = 1
# while i <= 10:
#     print(num * i)
#     i += 1


#  for loop

# num = int(input("Enter number: "))

# for i in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10):
#     print(num * i)


# Pass statement 

# for i in range(5):
#     pass

# print("some useful work in future")

# Write  a program to to find the sum of first n numbers . (Using While loop)
# while loop example
# n = 5
# sum = 0
# i = 1
# while i <= n:
#     sum += i
#     i += 1
# print("total sum =" , sum)


#  for loop example
# n = 9
# sum = 0
# for i in range(1 , n+1):
#     sum += i

# print("total sum =" , sum)


# Write a progrsm to find the factorial of first n numbers. (using for loop)

#  for loop example
# n = 5
# fact = 1
# for i in range(1 , n+1):
#     fact  *= i

# print("factorial value =" , fact)


n = 5
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1
print("factorial value =" , fact)



    








