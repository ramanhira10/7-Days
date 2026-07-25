# Create a text file containing five technology names and print them one by one.

with open('technologies.txt', "r") as file:
  content = file.read()

print(content)