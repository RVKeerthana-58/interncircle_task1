"""
unit_converter.py - Kilometers -> Miles and Celsius -> Fahrenheit.
"""

from utils import get_number, format_number

KM_TO_MILES_FACTOR = 0.621371
ABSOLUTE_ZERO_C = -273.15  # the coldest temperature that physically exists


# ---------- Conversion functions ----------

def km_to_miles(kilometers):
    """Convert kilometers to miles. Distances cannot be negative."""
    if kilometers < 0:
        raise ValueError("Distance cannot be negative.")
    return kilometers * KM_TO_MILES_FACTOR


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit.

    Negative temperatures are allowed (it can be -5 C outside!),
    but nothing can be colder than absolute zero (-273.15 C).
    """
    if celsius < ABSOLUTE_ZERO_C:
        raise ValueError("Temperature cannot be below absolute zero (-273.15 C).")
    return (celsius * 9 / 5) + 32


# ---------- User interface ----------

def show_unit_menu():
    """Print the unit converter submenu."""
    print("\n--- UNIT CONVERTER ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")
    print("3. Back to Main Menu")


def run_unit_converter():
    """Run the unit converter submenu until the user chooses to go back."""
    while True:
        show_unit_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "3":
            return

        if choice == "1":
            value = get_number("Enter distance in kilometers: ")
            try:
                miles = km_to_miles(value)
            except ValueError as error:
                print(f"  [Error] {error}")
            else:
                print(f"\n  {format_number(value)} km = {format_number(miles)} miles")

        elif choice == "2":
            value = get_number("Enter temperature in Celsius: ")
            try:
                fahrenheit = celsius_to_fahrenheit(value)
            except ValueError as error:
                print(f"  [Error] {error}")
            else:
                print(f"\n  {format_number(value)} C = {format_number(fahrenheit)} F")

        else:
            print("  [Error] Invalid choice. Please enter 1-3.")
