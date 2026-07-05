# Reverse a string
'''
text = input("Enter any valid string which can be reversed: ")

str_length = len(text)

counter = str_length - 1

reversed_string = ""

while counter >= 0:
  reversed_string += text[counter]
  counter -= 1

print(reversed_string)
'''
text = input("Enter a string to reverse: ")
reversed_text = text[::-1]
print(reversed_text)

'''
Write the loop version first to understand how it works.
Then learn the slicing version because that's what you'll most often see in production code.
'''