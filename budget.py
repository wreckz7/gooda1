"""Integer-cent budget calculator. All inputs are nonnegative integers; deficits are valid results."""
import argparse
import re

def parse_cents(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{1,12}", value.strip()):
        raise ValueError("Enter 1-12 digits of whole cents, such as 1250; no signs or decimals.")
    return int(value.strip())

def calculate_remaining(income, expenses):
    values = [income] + list(expenses)
    if any(type(value) is not int or value < 0 or value > 999999999999 for value in values):
        raise ValueError("Income and expenses must be nonnegative integer cents (at most 12 digits).")
    return income - sum(values[1:])

def money(cents):
    sign = "-" if cents < 0 else ""
    dollars, remainder = divmod(abs(cents), 100)
    return f"{sign}${dollars}.{remainder:02d}"

def main(argv=None):
    parser = argparse.ArgumentParser(description="Campus budget calculator; amounts are whole cents.")
    parser.add_argument("income", help="nonnegative income in cents")
    parser.add_argument("expenses", nargs="*", help="zero or more nonnegative expenses in cents")
    args = parser.parse_args(argv)
    try:
        income = parse_cents(args.income)
        expenses = [parse_cents(value) for value in args.expenses]
        remaining = calculate_remaining(income, expenses)
    except ValueError as error:
        parser.error(str(error))
    print(f"Income: {money(income)}")
    print(f"Expenses: {money(sum(expenses))}")
    print(f"Remaining: {money(remaining)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
