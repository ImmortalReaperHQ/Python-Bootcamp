"""Accept principal, interest rate and time. Calculate simple interest."""

principal = float(input("Enter Principal : "))

interest_rate = float(input("Enter Rate : "))

time = int(input("Enter Time : "))

simple_interest = (principal * interest_rate * time)/100

print(f"Simple Interest : {simple_interest}")