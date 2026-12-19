"""
currency_converter.py - Live currency conversion using the free Frankfurter API.

Frankfurter needs no API key. We use only Python's built-in libraries
(urllib and json), so there is nothing extra to install.

Example request:
    https://api.frankfurter.dev/v1/latest?base=USD&symbols=INR
Example response:
    {"amount": 1.0, "base": "USD", "date": "2026-12-18", "rates": {"INR": 83.2}}
"""

import json
import socket
import urllib.error
import urllib.parse
import urllib.request

from utils import get_number, format_number

API_URL = "https://api.frankfurter.dev/v1/latest"
TIMEOUT_SECONDS = 10
SUPPORTED_CURRENCIES = ("USD", "INR", "EUR", "GBP", "JPY")


class CurrencyError(Exception):
    """Raised for any currency problem (bad code, no internet, bad reply...)."""


# ---------- Core functions ----------

def validate_currency_code(code):
    """Return the code in upper case, or raise CurrencyError if unsupported."""
    cleaned = str(code).strip().upper()
    if cleaned not in SUPPORTED_CURRENCIES:
        raise CurrencyError(
            f"'{code}' is not supported. Choose from: {', '.join(SUPPORTED_CURRENCIES)}."
        )
    return cleaned


def get_exchange_rate(from_currency, to_currency):
    """Download the current exchange rate from_currency -> to_currency."""
    from_currency = validate_currency_code(from_currency)
    to_currency = validate_currency_code(to_currency)

    if from_currency == to_currency:
        return 1.0  # no need to call the internet

    query = urllib.parse.urlencode({"base": from_currency, "symbols": to_currency})
    url = f"{API_URL}?{query}"
    request = urllib.request.Request(url, headers={"User-Agent": "calculator-project/1.0"})

    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            data = json.loads(response.read().decode("utf-8"))
        return float(data["rates"][to_currency])
    except urllib.error.HTTPError as error:
        raise CurrencyError(f"The exchange-rate service returned an error (HTTP {error.code}).") from error
    except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError) as error:
        raise CurrencyError("Could not connect to the internet. Please check your connection.") from error
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise CurrencyError("Received an unexpected reply from the exchange-rate service.") from error


def calculate_converted_amount(amount, rate):
    """Multiply the amount by the exchange rate."""
    if amount < 0:
        raise CurrencyError("Amount cannot be negative.")
    return amount * rate


def convert_currency(amount, from_currency, to_currency):
    """Convert an amount and return (converted_amount, rate)."""
    if amount < 0:
        raise CurrencyError("Amount cannot be negative.")
    rate = get_exchange_rate(from_currency, to_currency)
    return calculate_converted_amount(amount, rate), rate


# ---------- User interface ----------

def ask_currency(prompt):
    """Ask for a currency code until the user enters a supported one."""
    while True:
        code = input(prompt).strip()
        try:
            return validate_currency_code(code)
        except CurrencyError as error:
            print(f"  [Error] {error}")


def run_currency_converter():
    """Run the currency converter until the user chooses to go back."""
    while True:
        print("\n--- CURRENCY CONVERTER ---")
        print(f"Supported currencies: {', '.join(SUPPORTED_CURRENCIES)}")
        print("1. Convert currency")
        print("2. Back to Main Menu")
        choice = input("Enter your choice: ").strip()

        if choice == "2":
            return
        if choice != "1":
            print("  [Error] Invalid choice. Please enter 1 or 2.")
            continue

        source = ask_currency("From currency (e.g. USD): ")
        target = ask_currency("To currency   (e.g. INR): ")
        amount = get_number(f"Amount in {source}: ")

        try:
            converted, rate = convert_currency(amount, source, target)
        except CurrencyError as error:
            print(f"  [Error] {error}")
        else:
            print(f"\n  Exchange rate: 1 {source} = {format_number(rate, 4)} {target}")
            print(f"  {format_number(amount, 2)} {source} = {format_number(converted, 2)} {target}")
