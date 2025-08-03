# Basic Calculator Program

# Asking the user to input two numbers
num1 = float(input("Enter the first number: "))   # e.g., 8
num2 = float(input("Enter the second number: "))  # e.g., 4

# Asking the user to choose an operation
operation = input("Enter an operation (+, -, *, /): ")

# Performing the operation and printing the result
if operation == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == '-':
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Cannot divide by zero.")
else:
    print("Invalid operation! Please enter +, -, * or /.")
