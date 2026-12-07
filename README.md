# Campus budget command-line tool

A small Python application for a fictional campus budget. It adds all expense amounts and reports income, expenses and the remaining balance using integer cents throughout. No network, accounts or real financial data are used.

## Requirements and setup
Python 3.9 or newer; standard library only. No packages, API keys or dependency installation are needed. Clone this repository, enter its directory and check `python3 --version`.

## Run
```sh
python3 budget.py 10000 1200 2300
```
Expected output:
```text
Income: $100.00
Expenses: $35.00
Remaining: $65.00
```
Income is required. Expenses are optional: `python3 budget.py 10000` reports $100.00 remaining. Zero is valid. Values are whole nonnegative cents, with at most 12 digits per amount; surrounding whitespace is stripped. Decimal dollars, signed values, letters, missing income and empty strings are rejected with an explanation and exit code 2. For example, `python3 budget.py ""` and `python3 budget.py 1000 -100` must fail. There is no silent conversion to zero. Expenses greater than income produce a negative remaining balance, not a hidden deficit.

## Verify
```sh
python3 -m unittest discover -s tests -v
```
The suite exercises normal and multiple expenses, zero, empty/no expense inputs, malformed/negative/decimal/scientific/oversized inputs, deficits, formatting and the real CLI's exit codes. Tests require no network and write no files.

## Structure and assumptions
`budget.py` separates input parsing, calculation, currency formatting and CLI handling. `tests/test_budget.py` tests the assignment contract. This is a single-currency demonstration; it does not track dates, recurring costs, taxes or saved budgets. The 12-digit input cap is an explicit application limit, not a limit of Python's integer type. The `money` function formats derived negative balances as `-$2.00`.

All examples are fictional teaching material. No credentials are required or included.
