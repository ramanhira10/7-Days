# Print numbers from 1 to 100, but skip all multiples of 3.
for number in range(1, 101, 1):
  if (number % 3 == 0):
    continue
  print(number)