# Remove duplicates from list

list = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]

dict = {}

unique_elements = []

for each_element in list:
  if dict.get(each_element):
    dict[each_element] += 1
  else:
    dict[each_element] = 1

for keys in dict.keys():
  unique_elements.append(keys)

print(unique_elements)