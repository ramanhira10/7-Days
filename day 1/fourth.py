# Ask the user for two numbers,
# convert them to integers,
# and print their sum, difference, product, and quotient.

num1 = int(input("Enter your first number: "))
num2 = int(input("Enter your second number: "))

sum = num1 + num2
difference = num2 - num1
product = num1 * num2
quotient = num2 // num1

print(f"sum: {sum}, difference: {difference}, product: {product}, quotient: {quotient}")