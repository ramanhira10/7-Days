# Count the number of lines in a text file.

with open("technologies.txt", "r") as file:
  content_lines = file.readlines()

print(len(content_lines))


