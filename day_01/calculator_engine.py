"""Ask for two numbers and display their:
- Sum
- Difference
- Product
- Quotient
- Remainder"""

num1 = int(input("Enter a number : "))

num2 = int(input("Enter another number(division and modulus by zero is not possible) : "))

print(f"Sum : {num1 + num2}")
print(f"Difference : {num1 - num2}")
print(f"Product : {num1 * num2}")
print(f"Quotient : {num1 / num2}")
print(f"Remainder : {num1 % num2}")