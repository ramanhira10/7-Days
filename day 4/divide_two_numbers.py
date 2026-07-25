# Ask the user for two numbers and divide them, handling invalid input and division by zero with try-except

try:
  number1 = int(input("Enter first number for division: "))
  number2 = int(input("Enter second number for division: "))
  print(f"The division of {number1} by {number2} is: {number1 // number2}")
  
except ValueError:
  print("invalid input number")

except ZeroDivisionError:
  print("Cannot divide by zero.")
