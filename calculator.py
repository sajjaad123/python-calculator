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


def long_division(dividend, divisor, show_steps=True):
    """Performs long division and returns quotient, remainder, and optional step-by-step breakdown."""
    if divisor == 0:
        raise ValueError("Cannot divide by zero")

    dividend = int(dividend)
    divisor = int(divisor)
    is_negative = (dividend < 0) ^ (divisor < 0)
    dividend = abs(dividend)
    divisor = abs(divisor)

    quotient = 0
    remainder = 0
    steps = []

    dividend_str = str(dividend)
    current = 0

    for i, digit in enumerate(dividend_str):
        current = current * 10 + int(digit)
        digit_quotient = current // divisor

        if digit_quotient > 0 or quotient > 0:
            quotient = quotient * 10 + digit_quotient
            if show_steps:
                steps.append(f"Step {len(steps) + 1}: {current} ÷ {divisor} = {digit_quotient}, remainder {current - digit_quotient * divisor}")
            current = current - digit_quotient * divisor
        elif show_steps and i < len(dividend_str) - 1:
            steps.append(f"Step {len(steps) + 1}: {current} < {divisor}, bring down next digit")

    remainder = current
    if is_negative and quotient != 0:
        quotient = -quotient

    return quotient, remainder, steps


def calculate(num1, operator, num2):
    """Performs a calculation based on the operator provided."""
    operations = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide
    }

    if operator == '//':
        return long_division(num1, num2)

    if operator not in operations:
        raise ValueError(f"Invalid operator: {operator}. Use +, -, *, /, or // (long division)")

    return operations[operator](num1, num2)


def main():
    """Runs the interactive calculator loop."""
    print("Simple Calculator")
    print("Operators: +, -, *, /, // (long division)")
    print("Enter 'quit' to exit")
    print("-" * 40)

    while True:
        try:
            user_input = input("\nEnter calculation (e.g., 5 + 3 or 125 // 7): ").strip()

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

            if operator == '//':
                quotient, remainder, steps = result
                print("\n--- Long Division ---")
                for step in steps:
                    print(f"  {step}")
                print(f"\nQuotient: {quotient}")
                print(f"Remainder: {remainder}")
                print(f"Verification: {quotient} × {int(num2)} + {remainder} = {quotient * int(num2) + remainder}")
            else:
                print(f"Result: {result}")

        except ValueError as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
