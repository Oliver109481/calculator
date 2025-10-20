"""
Filename: simple_calculator.py
Author: <Santamaria, Oliver>
Created: <9/3/2025>
Instructor: Holtslander
"""
# num=input("type a number.\n")
# num=int(num)
# if num%2==0:
#     print(f"{num} is an even number.")
# elif num%5==0:
#     print(f"then its divisible by 5.")
# else:
#     print(f"{num} is an odd number.")
# print("Done.")

print("Welcome to Simple Calculator! This program will calculate the sum, difference, product and quotient of two numbers.")
print("Please enter each number as an integer and exclude zero, no zeros!\n")
num1 = int(input("Enter your first number:\n "))
num2 = int(input("Enter your second number:\n "))
print(f"the sum of{num1} and {num2} is {num1+num2}")
print(f"the difference of{num1} and {num2} is {num1-num2}")
print(f"the product of{num1} and {num2} is {num1*num2}")
print(f"The quotient of {num1} and {num2} is {num1/num2}")
print("Thank you for using Simple Calculator!")
