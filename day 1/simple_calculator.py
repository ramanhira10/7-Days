# Simple Calculator

number1 = int(input("Enter your first number: "))

operator_string = "what would you like to do + for Add, - for Subtract, x for multiplication and / for division: "
operator = input(operator_string)

number2 = int(input("Now, Enter your second number: "))

result = 0

if operator == "+":
  result = number1 + number2
elif operator == "-":
  result = number1 - number2
elif operator == "x":
  result = number1 * number2
elif operator == "/":
  if number2 == 0:
    result = "not defined"
  else:
    result = number1 / number2
else:
  result = "can not be calculated"

print(f" {number1} {operator} {number2} = {result}")