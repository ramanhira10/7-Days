# Find largest number in list
'''
number_list = [10, 20, 30, 40]

largest_number = number_list[0]

for numbr in number_list:
  if largest_number < numbr:
    largest_number = numbr

print(f"The largest number from list is: {largest_number}")
'''

numbers = [10, 20, 30, 40]

if numbers:
    largest_number = max(numbers)
    print(f"The largest number in the list is: {largest_number}")
else:
    print("The list is empty.")