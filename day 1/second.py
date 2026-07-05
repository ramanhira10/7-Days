# Create a list of your five favorite technologies and print each one using a for loop.

favorite_technologies = ["Python", "JavaScript", "React", "Database", "SQL"]

print("Your favorite technologies are:")

for index, each_technology in enumerate(favorite_technologies, start=1):
  print (f"{index:>2}. {each_technology}")