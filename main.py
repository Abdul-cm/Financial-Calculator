import sys
from financial_calculator import FinancialCalculator
from rich.console import Console
from rich.table import Table

def get_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Value must be non-negative.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Value must be positive.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter an integer.")

def main():
    console = Console()
    console.print("[bold cyan]Financial Calculator[/bold cyan]")
    menu = Table(show_header=True, header_style="bold magenta")
    menu.add_column("Option", style="dim")
    menu.add_column("Description")
    menu.add_row("1", "Compound Interest")
    menu.add_row("2", "Loan Payment")
    menu.add_row("3", "Investment Growth")
    menu.add_row("4", "Mortgage Cost")
    menu.add_row("5", "Future Value of Annuity")
    menu.add_row("6", "Present Value")
    menu.add_row("7", "APR Calculation")
    console.print(menu)
    choice = get_int("Choose an option (1-7): ")

    if choice == 1:
        principal = get_float("Principal amount: ")
        rate = get_float("Annual interest rate (as decimal, e.g. 0.05): ")
        times = get_int("Times compounded per year: ")
        years = get_float("Years: ")
        amount = FinancialCalculator.compound_interest(principal, rate, times, years)
        table = Table(title="Compound Interest Result")
        table.add_column("Principal", justify="right")
        table.add_column("Rate")
        table.add_column("Times Compounded")
        table.add_column("Years")
        table.add_column("Future Value", style="bold green")
        table.add_row(f"{principal:.2f}", f"{rate:.4f}", str(times), f"{years}", f"{amount:.2f}")
        console.print(table)
    elif choice == 2:
        principal = get_float("Loan amount: ")
        rate = get_float("Annual interest rate (as decimal, e.g. 0.05): ")
        years = get_int("Years: ")
        payment = FinancialCalculator.loan_payment(principal, rate, years)
        table = Table(title="Loan Payment Result")
        table.add_column("Principal", justify="right")
        table.add_column("Rate")
        table.add_column("Years")
        table.add_column("Monthly Payment", style="bold green")
        table.add_row(f"{principal:.2f}", f"{rate:.4f}", str(years), f"{payment:.2f}")
        console.print(table)
    elif choice == 3:
        principal = get_float("Initial investment: ")
        rate = get_float("Annual growth rate (as decimal, e.g. 0.07): ")
        years = get_int("Years: ")
        future_value = FinancialCalculator.investment_growth(principal, rate, years)
        table = Table(title="Investment Growth Result")
        table.add_column("Principal", justify="right")
        table.add_column("Rate")
        table.add_column("Years")
        table.add_column("Future Value", style="bold green")
        table.add_row(f"{principal:.2f}", f"{rate:.4f}", str(years), f"{future_value:.2f}")
        console.print(table)
    elif choice == 4:
        principal = get_float("Mortgage amount: ")
        rate = get_float("Annual interest rate (as decimal, e.g. 0.04): ")
        years = get_int("Years: ")
        monthly, total, interest = FinancialCalculator.mortgage_cost(principal, rate, years)
        table = Table(title="Mortgage Cost Result")
        table.add_column("Principal", justify="right")
        table.add_column("Rate")
        table.add_column("Years")
        table.add_column("Monthly Payment", style="bold green")
        table.add_column("Total Paid")
        table.add_column("Total Interest")
        table.add_row(f"{principal:.2f}", f"{rate:.4f}", str(years), f"{monthly:.2f}", f"{total:.2f}", f"{interest:.2f}")
        console.print(table)
    elif choice == 5:
        payment = get_float("Periodic payment: ")
        rate = get_float("Interest rate per period (as decimal, e.g. 0.05): ")
        periods = get_int("Number of periods: ")
        fv_annuity = FinancialCalculator.future_value_annuity(payment, rate, periods)
        table = Table(title="Future Value of Annuity Result")
        table.add_column("Payment", justify="right")
        table.add_column("Rate")
        table.add_column("Periods")
        table.add_column("Future Value", style="bold green")
        table.add_row(f"{payment:.2f}", f"{rate:.4f}", str(periods), f"{fv_annuity:.2f}")
        console.print(table)
    elif choice == 6:
        future_value = get_float("Future value: ")
        rate = get_float("Interest rate per period (as decimal, e.g. 0.05): ")
        periods = get_int("Number of periods: ")
        pv = FinancialCalculator.present_value(future_value, rate, periods)
        table = Table(title="Present Value Result")
        table.add_column("Future Value", justify="right")
        table.add_column("Rate")
        table.add_column("Periods")
        table.add_column("Present Value", style="bold green")
        table.add_row(f"{future_value:.2f}", f"{rate:.4f}", str(periods), f"{pv:.2f}")
        console.print(table)
    elif choice == 7:
        nominal_rate = get_float("Nominal annual rate (as decimal, e.g. 0.05): ")
        compounding_periods = get_int("Compounding periods per year: ")
        apr = FinancialCalculator.apr(nominal_rate, compounding_periods)
        table = Table(title="APR Calculation Result")
        table.add_column("Nominal Rate", justify="right")
        table.add_column("Compounding Periods")
        table.add_column("APR", style="bold green")
        table.add_row(f"{nominal_rate:.4f}", str(compounding_periods), f"{apr:.4f}")
        console.print(table)
    else:
        console.print("[bold red]Invalid choice.[/bold red]")

if __name__ == "__main__":
    main()
