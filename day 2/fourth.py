# Write a function factorial(number) using a while loop.

def factorial(n):
  fact = 1
    
  while n > 1:
    fact = fact * n
    n -= 1

  return fact

number = int(input("Enter the number for calculating its factorial: "))

print(factorial(number))
  