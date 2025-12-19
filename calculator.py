"""A simple command-line calculator that performs basic arithmetic operations."""


def add(a, b):
    """Returns the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Returns the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Returns the product of two numbers."""
    return a * b


def divide(a, b):
    """Returns the quotient of two numbers, raising an error if dividing by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def calculate(num1, operator, num2):
    """Performs a calculation based on the operator provided."""
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide
    }

    if operator not in operations:
        raise ValueError(f"Invalid operator: {operator}. Use +, -, *, or /")

    return operations[operator](num1, num2)


def main():
    """Runs the interactive calculator loop."""
    print("Simple Calculator")
    print("Enter 'quit' to exit")
    print("-" * 20)

    while True:
        try:
            user_input = input("\nEnter calculation (e.g., 5 + 3): ").strip()

            if user_input.lower() == 'quit':
                print("Goodbye!")
                break

            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Please use: number operator number")
                continue

            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])

            result = calculate(num1, operator, num2)
            print(f"Result: {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
