def calculator():
    """A simple calculator function."""
    try:
        # Prompt for two numbers
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        # Prompt for the operation choice
        op = input("Choose operation (+, -, *, /): ")

        # Perform the calculation
        if op == '+':
            result = num1 + num2
            print(f"Result: {num1} + {num2} = {result}")
        elif op == '-':
            result = num1 - num2
            print(f"Result: {num1} - {num2} = {result}")
        elif op == '*':
            result = num1 * num2
            print(f"Result: {num1} * {num2} = {result}")
        elif op == '/':
            if num2 != 0:
                result = num1 / num2
                print(f"Result: {num1} / {num2} = {result}")
            else:
                print("Error: Division by zero is not allowed.")
        else:
            print("Error: Invalid operation choice. Please use +, -, *, or /")

    except ValueError:
        print("Error: Invalid input. Please enter valid numbers.")

# Run the calculator
calculator()