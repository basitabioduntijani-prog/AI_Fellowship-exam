


# Basic Calculator with Continuous Use

# Define functions for each operation
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"

# Main program loop

while True:
    try:
        # Ask user for input
        
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        operation = input("Choose operation (+, -, *, /) or 'exit' to quit: ")

        if operation == 'exit':
            print("Exiting calculator... Goodbye!")
            break
        elif operation == '+':
            print("Result:", add(num1, num2))
        elif operation == '-':
            print("Result:", subtract(num1, num2))
        elif operation == '*':
            print("Result:", multiply(num1, num2))
        elif operation == '/':
            result = divide(num1, num2)
            print(result if isinstance(result, str) else f"Result: {result}")
        else:
            print("Invalid operation. Please choose +, -, *, /, or 'exit'.")

    except ValueError:
        print("Error: Please enter valid numbers.")
