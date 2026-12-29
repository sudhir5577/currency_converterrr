"""Convert currencies using Fixer rates. Set FIXER_API_KEY before running."""
import os
from decimal import Decimal, InvalidOperation

import requests


def load_rates():
    key = os.getenv("FIXER_API_KEY")
    if not key:
        raise SystemExit("Set FIXER_API_KEY before starting the converter.")
    try:
        response = requests.get(
            "https://data.fixer.io/api/latest", params={"access_key": key}, timeout=12
        )
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError):
        raise SystemExit("Could not retrieve rates. Check your network and API plan.") from None
    if not isinstance(data, dict) or not data.get("success") or not data.get("rates"):
        raise SystemExit("Rates unavailable. Check your Fixer API key and quota.")
    return data["rates"]


def convert(amount, source, target, rates):
    amount = Decimal(amount)
    if not amount.is_finite():
        raise ValueError("Use a finite amount.")
    return amount * Decimal(str(rates[target])) / Decimal(str(rates[source]))


def main():
    rates = load_rates()
    print("Enter an amount and two codes (100 USD INR), SHOW for codes or Q to quit.")
    while True:
        try:
            query = input("> ").strip().upper()
        except (EOFError, KeyboardInterrupt):
            break
        if query == "Q":
            break
        if query == "SHOW":
            print(" ".join(sorted(rates)))
            continue
        try:
            amount, source, target = query.split()
            result = convert(amount, source, target, rates)
            print(f"{amount} {source} = {result:.2f} {target}")
        except KeyError:
            print("Unknown currency. Type SHOW for available codes.")
        except (ValueError, InvalidOperation, ArithmeticError):
            print("Invalid input or rate. Example: 100 USD INR")


if __name__ == "__main__":
    main()
