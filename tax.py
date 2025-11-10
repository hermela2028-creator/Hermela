def calculate_tax(income):
    if income <= 2000:
        tax = income * 0
    elif 2001 <=income <= 4000:
        tax = income * 0.15
    elif 4000 <= income <= 7000:
        tax = income * 0.20
    elif 7001 <= income <= 10000:
        tax = income * 0.25
    elif 10001 <= income <= 14000:
        tax = income * 0.30
    elif income >= 14001:
        tax = income * 0.35

    net_income = income - tax
    return tax, net_income


income = float(input("Enter your annual income: "))
tax, net = calculate_tax(income)

print(f"Total tax owed: ${tax:.2f}")
print(f"Net income after tax: ${net:.2f}")
