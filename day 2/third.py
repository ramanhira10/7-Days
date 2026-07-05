# Write a function is_prime(number) that returns True 
# if the number is prime, otherwise False.

def is_prime(number):
  if number < 2:
    return True
  
  for divisor in range(2, number):
    if (number % divisor == 0):
      return False
  
  return True

print(is_prime(23))
print(is_prime(27))
print(is_prime(1))
print(is_prime(2))
print(is_prime(3))
print(is_prime(5))

'''
def is_prime(number):
  if number < 2:
      return False

  if number == 2:
      return True

  if number % 2 == 0:
      return False

  for divisor in range(3, int(number ** 0.5) + 1, 2):
      if number % divisor == 0:
          return False

  return True
'''