import math

class FinancialCalculator:
    @staticmethod
    def compound_interest(principal, rate, times_compounded, years):
        # Compound Interest Formula: A = P * (1 + r/n)^(nt)
        amount = principal * (1 + rate / times_compounded) ** (times_compounded * years)
        return amount

    @staticmethod
    def future_value_annuity(payment, rate, periods):
        # FV of ordinary annuity: FV = P * ((1 + r)^n - 1) / r
        if rate == 0:
            return payment * periods
        return payment * ((1 + rate) ** periods - 1) / rate

    @staticmethod
    def present_value(future_value, rate, periods):
        # PV = FV / (1 + r)^n
        return future_value / ((1 + rate) ** periods)

    @staticmethod
    def apr(nominal_rate, compounding_periods):
        # APR = (1 + nominal_rate / compounding_periods) ** compounding_periods - 1
        return (1 + nominal_rate / compounding_periods) ** compounding_periods - 1

    @staticmethod
    def loan_payment(principal, annual_rate, years):
        monthly_rate = annual_rate / 12
        payments = years * 12
        if monthly_rate == 0:
            return principal / payments
        payment = principal * (monthly_rate * (1 + monthly_rate) ** payments) / ((1 + monthly_rate) ** payments - 1)
        return payment

    @staticmethod
    def investment_growth(principal, annual_rate, years):
        return principal * (1 + annual_rate) ** years

    @staticmethod
    def mortgage_cost(principal, annual_rate, years):
        monthly_payment = FinancialCalculator.loan_payment(principal, annual_rate, years)
        total_paid = monthly_payment * years * 12
        interest_paid = total_paid - principal
        return monthly_payment, total_paid, interest_paid
