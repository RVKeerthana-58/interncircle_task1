"""
calculator.py - Basic calculator (add, subtract, multiply, divide).

The math functions are "pure": they only take numbers and return a result.
That makes them easy to test. The menu function at the bottom handles
all the user interaction.
"""

from utils import get_number, format_number


# ---------- Arithmetic functions ----------

def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def multiply(a, b):
    """Return a * b."""
    return a * b


def divide(a, b):
    """Return a / b. Raises ZeroDivisionError if b is zero."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


# Dictionary that maps an operator symbol to its function.
OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a, operator, b):
    """Look up the operator and apply it to a and b."""
    if operator not in OPERATIONS:
        raise ValueError(f"Unknown operator: {operator!r}")
    return OPERATIONS[operator](a, b)


# ---------- User interface ----------

def show_calculator_menu():
    """Print the calculator submenu."""
    print("\n--- BASIC CALCULATOR ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Back to Main Menu")


def run_calculator():
    """Run the calculator submenu until the user chooses to go back."""
    # Menu choice -> operator symbol
    choices = {"1": "+", "2": "-", "3": "*", "4": "/"}

    while True:
        show_calculator_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "5":
            return  # back to the main menu

        if choice not in choices:
            print("  [Error] Invalid choice. Please enter 1-5.")
            continue

        operator = choices[choice]
        first = get_number("Enter first number: ")
        second = get_number("Enter second number: ")

        try:
            result = calculate(first, operator, second)
        except ZeroDivisionError as error:
            print(f"  [Error] {error}")
        else:
            print(f"\n  Result: {format_number(first)} {operator} "
                  f"{format_number(second)} = {format_number(result)}")
