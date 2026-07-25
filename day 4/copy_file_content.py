# Copy the contents of one text file into another.

with open("technologies.txt", "r") as file:
  content = file.read()

with open("techonologies_copy.txt", "w") as file:
  file.write(content)

with open("techonologies_copy.txt", "r") as file:
  copied_content = file.read()

print(copied_content)