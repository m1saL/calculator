"""
Filename: simple_calculator.py
Author: <long, misa>
Created: <07/02/2011>
Instructor: Holtslander
"""

num1 = input("please input your first number without any commas.\n")
num2 = input("please input your second number without any commas.\n")

num1 = int(num1)
num2 = int (num2)

input("Addition")
print(f"{num1} + {num2} = {num1 + num2}")

input("subtraction")
print(f"{num1} - {num2} = {num1 - num2}")

input("multiplication")
print(f"{num1} * {num2} = {num1 * num2}")

input("Division")
print(f"{num1} / {num2} = {num1 / num2}")

print("Thank you for letting me use your calculator.")