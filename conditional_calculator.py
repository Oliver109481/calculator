"""
Filename: conditional_calculator.py
Author: <Santamaria, Oliver>
Created: <09/09/2025>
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

print("Welcome to Conditional Calculator! This program will calculate the sum, difference, product and quotient of two numbers.\n"
      "Please enter each number as an integer without commas and no decimal points. ")
num1=input("Please enter first number.\n")
op=input("Please enter operator\n"
         "+: For addition\n"
         "-: For subtraction\n"
         "*: For multiplication\n"
         "/: For division\n"
         "Make sure to use the symbols and not the actual words.\n")
num2=input("Please enter second number.\n")

num1=int(num1)
num2=int(num2)

if op=="+":
    print(f"Addition:\n"
          f"{num1}+{num2}={num1+num2}")
elif op=="-":
    print(f"Subtraction:\n"
          f"{num1}-{num2}={num1-num2}")
elif op=="*":
    print(f"Multiplication:\n"
          f"{num1}*{num2}={num1*num2}")
elif op=="/":
    print(f"Division:\n"
          f"{num1}/{num2}={num1/num2}")
print("Thank you for using Conditional Calculator!")
