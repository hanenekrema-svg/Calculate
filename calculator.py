class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
from calculator import Calculator

calc = Calculator()

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operation = input("Choose operation (+, -, *, /): ")

if operation == "+":
    result = calc.add(num1, num2)
elif operation == "-":
    result = calc.subtract(num1, num2)
elif operation == "*":
    result = calc.multiply(num1, num2)
elif operation == "/":
    result = calc.divide(num1, num2)
else:
    print("Invalid operation")
    exit()

print("Result =", result)
