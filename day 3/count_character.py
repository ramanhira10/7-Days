# Count character frequency

characters = "abbcccddddeeeee"

character_dict = {}

for each_character in characters:
  if character_dict.get(each_character):
    character_dict[each_character] += 1
  else:
    character_dict[each_character] = 1

print(character_dict)