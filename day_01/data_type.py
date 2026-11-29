"""Ask the user to enter five values: an integer, decimal, text, Boolean-like input and a number as a string.

Print the data types of the variables and convert the numerical string to an integer."""

integer = int(input("Enter a number : "))

decimal = float(input("Enter a point number : "))

text = input("Enter a word : ")

is_student = True

numerical = input("Enter a number : ")

numerical = int(numerical)

print(type(integer))
print(type(decimal))
print(type(text))
print(type(is_student))
print(type(numerical))
