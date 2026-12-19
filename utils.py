"""
utils.py - Small helper functions shared by every module.

Keeping input-reading and number-formatting code here means we do not
repeat it in calculator.py, unit_converter.py and currency_converter.py.
"""

import math


def get_number(prompt):
    """Keep asking until the user types a valid number, then return it as a float.

    Rejects text such as "abc", empty input, and special values
    like "nan" or "inf", so the program never crashes on bad input.
    """
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)  # type conversion: str -> float
        except ValueError:
            print("  [Error] Invalid input. Please enter a number (e.g. 12 or 3.5).")
            continue

        if not math.isfinite(value):  # blocks nan / inf
            print("  [Error] Please enter a normal finite number.")
            continue

        return value


def format_number(value, decimals=6):
    """Return a number as a tidy string.

    Whole numbers lose the trailing ".0"  (8.0 -> "8"),
    other numbers are rounded to `decimals` places (0.1 + 0.2 -> "0.3").
    """
    rounded = round(value, decimals)
    if rounded == int(rounded):
        return f"{int(rounded):,}" if abs(rounded) >= 1000 else str(int(rounded))
    return f"{rounded:,.{decimals}f}".rstrip("0").rstrip(".")


def pause():
    """Wait for the user to press Enter (used before redrawing a menu)."""
    input("\nPress Enter to continue...")
