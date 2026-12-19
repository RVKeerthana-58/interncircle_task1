# Interactive Calculator & Unit Converter

A beginner-friendly **command-line (CLI) application** written in Python. It combines a basic calculator, a unit converter and a live currency converter in one menu-driven program.

## 1. Project Overview

The program runs in a terminal, shows a menu, and keeps running until you choose **Exit**. It never crashes on bad input: every mistake produces a clear error message and you are asked again.

The project was designed to practise core Python fundamentals using a clean, modular structure and automated tests.

## 2. Features

| Module | What it does |
|---|---|
| **Basic Calculator** | Addition, subtraction, multiplication, division. Blocks division by zero. Many calculations without restarting. |
| **Unit Converter** | Kilometers -> Miles (`miles = km x 0.621371`) and Celsius -> Fahrenheit (`F = C x 9/5 + 32`). Rejects negative distances and temperatures below absolute zero. |
| **Currency Converter** | Live rates between **USD, INR, EUR, GBP, JPY** using the free [Frankfurter API](https://frankfurter.dev) (no API key). Shows the exchange rate and converted amount. Handles no internet, timeouts and invalid currency codes. |

Other highlights: input validation everywhere, clean output formatting, `Ctrl+C` exits politely, 36 automated tests.

## 3. Technologies Used

- **Python 3.10+**
- Standard library only: `urllib`, `json`, `math`, `unittest`
- Frankfurter exchange-rate API (free, no key)
- `venv` virtual environment

There are **no third-party packages**, so `requirements.txt` has no dependencies listed.

## 4. Project Folder Structure

```
interactive_calculator_unit_converter/
|
|-- main.py                  # Entry point and main menu
|-- calculator.py            # Calculator logic + submenu
|-- unit_converter.py        # Unit conversions + submenu
|-- currency_converter.py    # Currency conversion (API) + submenu
|-- utils.py                 # Shared helpers (safe number input, formatting)
|-- requirements.txt         # Dependencies (none needed)
|-- README.md                # This file
|-- .gitignore               # Files Git should ignore
|-- run.bat                  # One-click Windows launcher
|
|-- tests/
    |-- __init__.py
    |-- test_calculator.py
    |-- test_unit_converter.py
    |-- test_currency_converter.py
```

## 5. Installation (Windows)

### Prerequisite
Install **Python 3.10 or newer** from <https://www.python.org/downloads/>. During installation, tick **"Add Python to PATH"**. Check it worked:

```
python --version
```

### Option A - Easiest: double-click `run.bat`
`run.bat` automatically: checks Python -> creates `venv` -> activates it -> installs dependencies -> starts the app.

### Option B - Manual setup
Open **Command Prompt** inside the project folder:

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

If PowerShell blocks activation, either use Command Prompt or run  
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first.

### macOS / Linux
```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## 6. How to Run

```
python main.py
```
Type the number of a menu option and press Enter. Choose **4** in the main menu to exit.

## 7. Example Usage

```
========================================
      INTERACTIVE CALCULATOR
         & UNIT CONVERTER
========================================

1. Basic Calculator
2. Unit Converter
3. Currency Converter
4. Exit

Enter your choice: 1

--- BASIC CALCULATOR ---
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Back to Main Menu
Enter your choice: 4
Enter first number: 10
Enter second number: 0
  [Error] Cannot divide by zero.
```

```
Enter distance in kilometers: 100
  100 km = 62.1371 miles

Enter temperature in Celsius: 37
  37 C = 98.6 F

From currency (e.g. USD): usd
To currency   (e.g. INR): inr
Amount in USD: 100
  Exchange rate: 1 USD = <live rate> INR
  100 USD = <converted amount> INR
```
(The currency rate is live, so the numbers change daily.)

## 8. Running the Tests

From the project folder:

```
python -m unittest discover -s tests -v
```

The tests cover all arithmetic operations, division by zero, conversion accuracy, invalid input, currency maths and API failures (no internet, timeout, HTTP error, bad reply). The currency tests use **mock** network calls, so they work offline and always give the same result.

## 9. Important Python Concepts Used

| Concept | Where to see it |
|---|---|
| **Variables & data types** (`str`, `int`, `float`, `dict`, `tuple`) | `OPERATIONS` dict and `SUPPORTED_CURRENCIES` tuple |
| **Functions** | One small function per job, e.g. `add()`, `km_to_miles()` |
| **Conditionals** (`if / elif / else`) | Menu handling in every `run_...()` function |
| **While loops** | Menus repeat until the user exits; `get_number()` repeats until input is valid |
| **For loops** | Listing/validating data where needed |
| **`input()` & type conversion** | `float(text)` in `utils.get_number()` |
| **Exception handling** (`try / except / else`) | `ZeroDivisionError`, `ValueError`, and network errors |
| **Custom exception** | `CurrencyError` in `currency_converter.py` |
| **String formatting** (f-strings) | All printed results |
| **Modular programming** | Logic split across files; `main.py` just ties them together |
| **Separation of logic and UI** | Calculation functions never call `input()`/`print()`, which makes them testable |
| **Unit testing** (`unittest`, `mock`) | `tests/` folder |

## 10. Troubleshooting

- **`'python' is not recognized`** - reinstall Python and tick "Add Python to PATH".
- **"Could not connect to the internet"** - the currency converter needs a connection; the other two features work offline.
- **Cannot run `run.bat`** - right-click -> *Run as administrator* is not needed; just make sure the ZIP was fully extracted first.
