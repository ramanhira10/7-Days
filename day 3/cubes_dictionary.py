# Create a dictionary where the keys are numbers 1–10 and the values are their cubes.

cube_dictionary = {
  number: number ** 3
  for number in range(1, 11)
}

print(cube_dictionary)