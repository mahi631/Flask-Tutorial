# Sum of two numbers using Function in Python

# def calc_sum(a , b): # parameters
#     sum = a + b
#     print(sum)
#     return sum

# calc_sum(3, 6) # Function call , arguments 

# # more line of code

# calc_sum(9, 5) # Function call, arguments


# # more line of code

# calc_sum(5, 1) # Function call, arguments

# Print Hello using Function

# def func_Hello():
#   print("Hello")
# func_Hello()


# def print_hello():
#   print("Hello")

# output = print_hello()
# print(output) #None


# Average of 3 numbers 

# def calc_avg(a, b, c):
#      sum = a + b + c
#      avg = sum /3 
#      print (avg)
#      return avg

# calc_avg(50, 80 , 70)

# print("Mahesh") #sep = ""
# print("Kumar")  #end = "\n"

# print("Mahesh" , end=" ") #sep = ""
# print("Kumar")  #end = "\n"


# Default paramters :- no accept default value in first parameter

# def cal_prod(a , b, c=5):
#     print( a * b * c)
#     return a * b * c

# cal_prod(3,5)


# write a program to print the length of a list. (list is the parameter)
# list = [1, 3, 5, 5]
# def func_list(list):
#     print(len(list))

# func_list(list)


# write a progrsm to print the elements of a list in single line. (list is the parameter)

# nums  = ["Grapes", "Apple", "Mango", "Orange"]
# def func_ele(list):
#      for item in list:
#       print(item , end=" ")

# func_ele(nums)


# Write a program to find the factorial of n . (n is the parameter)

# def func_fact(n):
#      fact = 1
#      for i in range(1 , n+1):
#          fact *= i
#      print(fact)

# func_fact(6)
        

# Write a progrsm to convert USD to INR

# def converter(usd_val):
#       inr_value = usd_val * 93.11
#       print(usd_val , "USD =", inr_value , "INR")

# converter(100)

# Write a progrsm to convert AUS Dollar to INR

# def converter(ausd_val):
#       inr_value = ausd_val * 61.80
#       print(ausd_val , "AUD =", inr_value , "INR")

# converter(100)


# Write a program to get user input and if number is odd then print "ODD" in String and if even then "Even" using function in Python

# def func_odd_even(num):
#       if num % 2 != 0:
#         print("odd")
#       else:
#           print("Even")
# user_num = int(input("Enter a number: "))
# func_odd_even(user_num)

# prints n to 1 backwars using recursion function

# recursive function
# def show(n):
#     if n == 0:
#       return 
#     print(n)
#     show(n-1)
#     print("End")
# show(3)


# calculate factorial of n number using recusion 

# def fact(n):
#   if(n == 1 or n == 0):
#         return 1
#   return fact(n-1) * n
# print(fact(5))

# Write a recursive function to print n to 95 naturals numbers.

# def natural(n):
#   if(n == 96):
#       return 
#   print(n)
#   natural(n+1)
# natural(1)


# Write a recursive function to calculate  the sum of n naturals numbers.

# def sum_natural(n):
#     if n <= 0:          # Base case: stops the recursion
#         return 0
#     return n + sum_natural(n - 1)

# sum  = sum_natural(10)  # Output: 15 (5 + 4 + 3 + 2 + 1)
# print(sum)
    

# Write a recusrsive function to print all elements in a list.[Hint:use list & index as a parameters]


def print_allElements(list, index=0):
     if(index == len(list)):
          return
     print(list[index])
     print_allElements(list, index+1)
nums = [2,5,6,"$","Car","Orange"]
print_allElements(nums)
    
    



        
          

