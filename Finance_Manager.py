import sys

moneyLeft = 0
income = float(input("Enter your total income this month:..."))
if income == 0 or income < 0:
    print(" You're broke, what the hell do you want to manage!?")
    sys.exit()
else:
    fixedExp = float(input("Enter total fixed expenses this month:..."))
    while fixedExp > income:
        print("Fixed expenses shouldn't be greater than the total income")
        fixedExp = float(input("Enter total fixed expenses this month:..."))
    moneyLeft = income - fixedExp
    bizExpenses = moneyLeft * 0.35
    savingsORsafeinvestments = moneyLeft * 0.4
    personalExpenses = moneyLeft * 0.2
    donations = moneyLeft * 0.05
    
    print(f"Business Expenses: {bizExpenses}£")
    print(f"Savings or safe investments: {savingsORsafeinvestments}£")
    print(f"Personal Expenses: {personalExpenses}£")
    print(f"Charity: {donations}£")

