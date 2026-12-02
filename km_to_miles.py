# n = int(input("Enter the n value : "))
# for i in range(n):
#   for j in range(n + 1):
#     print("*" , end= " ")
#   print()

#triangle

# n = int(input("Enter the value of n"))
# for i in range(1 , n+1):
#   for j in range(i):
#     print("*" , end= " ")
#   print()

#ulta triangle

# n = int(input("Enter the n value :"))
# for i in range(n+1):
#   for j in range(n-i+1):
#     print("*" , end=" ")
#   print()

#ulta trangle ek or method 

# n = int(input("Enter the value of n "))
# for i in range (n , 0 , -1):
#   for j in range(i):
#     print("*" , end= " ")
#   print()

#hollow star print (Square)

# n= int(input("Enter the value of n"))
# for i in range(n):
#   for j in range(n):
#     if i == 0 or i == n-1 or j == 0 or j == n-1:
#       print("*" , end= " ")
#     else:
#       print(" " , end= " ")
#   print()

#hollow triangle print

# n = int(input("Enter the value of n "))

# for i in range(1 , n + 1):
#   for j in range(1 , n + 1):
#     if j == 1 or j == i or i == n:
#       print("*" , end=" ")
#     else:
#       print(" " , end=" ")
#   print()

#Print x pattern

# n = int(input("Enter the value of n :"))

# for i in range(n):
#   for j in range(n):
#     if i == j or i + j == n - 1:
#       print("*" , end=" ")

#     else:
#       print(" ", end=" ")
#   print()

#n = int(input("Enter the value of n :"))

# for i in range(n):
#   for j in range(n):
#     if i == j or i + j == n - 1:
#       print("*" , end= " ")
#     else :
#       print(" " , end= " ")
#   print()

#triangle :

# n = int(input("Enter the value of n "))

# for i in range (1 , n + 1):
#   for j in range (i):
#     print("*" , end= " ")

#   print()

# n = int(input("Enter the value of n :"))

# for i in range(1 , n + 1):

#   for j in range(n - i):
#     print(" " , end=" ")

#   for j in range(2*i-1):
#     print("*" , end=" ")

#   print()

# inverted pyramid :

# n = int(input("Enter the value of n :"))
# for i in range(n , 0 , -1):

#   for j in range(n - i):
#     print(" " , end=" ")

#   for j in range(2*i-1):
#     print("*" , end=" ")

#   print()


#combine pyramid 

# n = int(input("enter the value of n :"))

#  #upper half
# for i in range(1 , n +1):
#   for j in range(n - i):
#     print(" " , end=" ")

#   for j in range(2*i-1):
#     print("x" , end=" ")

#   print()

#   #lower half

# for i in range(n - 1, 0 , -1):
#   for j in range(n - i):
#     print(" " , end=" ")

#   for j in range(2*i-1):
#     print("x" , end=" ")

#   print()


#another method 

# for i in range(4):
#   print("*")

# for i in range(5):
#   print("*" , end=" ")


# n = 4

# for i in range(n):
#   for j in range(n):
#     print("x", end=" ")
#   print()

# n = int(input("Enter the number of star :"))
# for i in range(1 , n + 1):
#   for j in range(i):
#     print("x" , end=" ")
#   print()

# n = int(input("Enter the value of n :"))

# for i in range(n , 0 , -1):
#   for j in range (i):
#     print("x" , end=" ")

#   print()


#n = int(input("Enter the number of n :"))

# for i in range(1 , n +1):
#   for j in range(n - i):
#     print(" " , end=" ")

#   for j in range(i):
#     print("x" , end=" ")

#   print()

# for i in range(n):
#   for j in range(n):

#     if i==0 or i==n-1 or j==0 or j==n-1 :
#       print("x" , end=" ")

#     else:
#       print(" ", end=" ")

#   print()

# numbers = [10 , 20 , 30 , 40 , 50 , 60 , 70 , 80]

# target = 70

# left = 0
# right = len(numbers) - 1

# while left <= right :
#   mid = (left + right) // 2

#   if numbers[mid] == target:
#     print("found")

#   elif numbers[mid] < target:
#     left = mid + 1

#   else :
#     right = mid -1

# def add(a , b):
#   return a + b

# x = add(10 , 20)
# y = add(30 , 40)

# print( x + y)

# def student( name , age):
#   print("Name :" , name)
#   print("Age :" , age)

# student("Piyush" , 21)
# student("Astha" , 20)
# student("Atharva :" , 21)
# student("Porvi" , 22)

# def student(name , age = 19):
#   print("Name" , name)
#   print("Age" , age)

# student("Rahul" , 21)
# student("Piyush")
# student("Astha")

# def add(*numbers):
#   total = 0

#   for num in numbers:
#     total = total + num

#   return total

# print(add(10 , 20 , 30 ))
# print(add(5 , 10 , 15 , 20 , 25))

# def student(**details):
#   print(details)

# student(namae = "Rahul" , age = 21 , city = "Banglore")

#LAMBDA DUNCTION 

# def square(n):
#   return n * n

# print(square(5))

# square = lambda n: n*n

# print(square(5))

# add = lambda a , b : a + b

# print(add(10 , 20))

# check = lambda n: "Even" if n % 2 == 0 else "Odd"

# print(check(7))
# print(int(check(input("Enter any number to check"))))

# max = lambda a , b : a if a > b else b

# print(max(27 , 69))

#RECUSRION PHASE 

# def countdown(n):
#   if n == 0:
#     return

#   print(n)
#   countdown(n - 1)

# countdown(5)

# for i in range(5 , 0 , -1):
#   print(i)

# def count(n):
#   if n == 0 :
#     return

#   print(n)
#   count(n - 1)

# count(5)

# def countdown(n):
#   if n == 0 :
#     return

#   print(n)

#   countdown(n - 1)

# countdown(5)

# def odd (n):
#   if n <= 0:
#     return

#   print(n)
#   odd(n - 2)

# odd(9)

# def fun(n):
#   if n == 0:
#     return

#   print(n)
#   fun(n-1)
#   print("Back" , n)

# fun(3)


# class Solution:
#     def reverseString(self, s: list[str]) -> None:

#         def reverse(left, right):

#             # Base case
#             if left >= right:
#                 return

#             # Swap characters
#             s[left], s[right] = s[right], s[left]

#             # Recursive call
#             reverse(left + 1, right - 1)

#         reverse(0, len(s) - 1)


# # Testing the solution
# s = ["h", "e", "l", "l", "o"]

# obj = Solution()
# obj.reverseString(s)

# print("Reversed string:", s)

# class Student:

#   def study(self):
#     print("Stundent is study")

# obj = Student()

# obj.study()

age = int(input("Enter the age : "))
if age >= 80:
  print("SSenior")

elif age >= 60 and age < 80 :
  print("Senior")
elif age >=24 and age < 60 :
  print("younge")
elif age>= 16 and age < 24:
  print("Teen")
else :
  print("Baby")