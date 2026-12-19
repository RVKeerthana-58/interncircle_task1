"""
main.py - Entry point of the Interactive Calculator & Unit Converter.

Run it with:   python main.py
"""

from calculator import run_calculator
from unit_converter import run_unit_converter
from currency_converter import run_currency_converter


def show_main_menu():
    """Print the main menu."""
    print()
    print("=" * 40)
    print("      INTERACTIVE CALCULATOR")
    print("         & UNIT CONVERTER")
    print("=" * 40)
    print()
    print("1. Basic Calculator")
    print("2. Unit Converter")
    print("3. Currency Converter")
    print("4. Exit")
    print()


def main():
    """Show the main menu in a loop until the user chooses Exit."""
    while True:
        show_main_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            run_calculator()
        elif choice == "2":
            run_unit_converter()
        elif choice == "3":
            run_currency_converter()
        elif choice == "4":
            print("\nThank you for using the application. Goodbye!")
            break
        else:
            print("  [Error] Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or Ctrl+Z: exit politely instead of showing an error trace
        print("\n\nProgram closed. Goodbye!")
