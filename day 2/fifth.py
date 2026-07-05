# Fibonacci series

number = int(input("Enter the number of terms for generating the fibonacci sequence: "))

first_term = 0
second_term = 1
print(first_term)
print(second_term)

for n in range(2, number + 1):
  next_term = first_term + second_term
  first_term = second_term
  second_term = next_term
  print(next_term)
  n = n + 1