
# Financial Calculator

A comprehensive Python-based financial calculator for investment returns, loan payments, mortgage costs, and more.

## Features
- Compound interest calculations
- Loan payment and amortization
- Investment growth projections
- Mortgage cost analysis
- Future value of annuity
- Present value calculations
- APR calculation
- User input validation
- Colorized and formatted CLI output (using `rich`)

## Requirements
- Python 3.8+
- rich

Install dependencies:
```bash
pip install rich
```

## Usage
Run the calculator from the command line:
```bash
python main.py
```

Follow the prompts to select a calculation and enter your values.

## Example
```
Financial Calculator
┏━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Option┃ Description                 ┃
┡━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
┃ 1     ┆ Compound Interest           ┃
┃ 2     ┆ Loan Payment                ┃
┃ 3     ┆ Investment Growth           ┃
┃ 4     ┆ Mortgage Cost               ┃
┃ 5     ┆ Future Value of Annuity     ┃
┃ 6     ┆ Present Value               ┃
┃ 7     ┆ APR Calculation             ┃
└───────┴──────────────────────────────┘
Choose an option (1-7): 1
Principal amount: 10000
Annual interest rate (as decimal, e.g. 0.05): 0.05
Times compounded per year: 12
Years: 10

┏━━━━━━━━━━┳━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━┳━━━━━━━━━━━━━━┓
┃ Principal┃ Rate ┃ Times Compounded ┃ Years┃ Future Value ┃
┡━━━━━━━━━━╇━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━╇━━━━━━━━━━━━━━┩
┃ 10000.00 ┆0.0500┆12                ┆10.0  ┆16470.09      ┃
└──────────┴──────┴──────────────────┴──────┴──────────────┘
```

## Author
GitHub: [Abdul-cm](https://github.com/Abdul-cm)
Email: samwra34@gmail.com
