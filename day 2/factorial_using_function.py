# calculate factorial using function

def factorial(n):
  if n <= 1:
    return 1
  return n * factorial(n - 1)


number = int(input("Enter the number for calculating its factorial: "))
print(factorial(number))