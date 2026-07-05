# Print the multiplication table of a user-provided number using a for loop.

def print_table(number_for_table):
  for number in range(1, 11):
    result = number_for_table * number
    print(f"{number_for_table} x {number} = {result}")

user_number = int(input("Enter any valid number: "))

print_table(user_number)