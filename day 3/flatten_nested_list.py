# Flatten a nested list
# next level challenge: How would you modify it to also flatten tuples?

def flatten_list(nested_list):
  flat_list = []
  
  for item in nested_list:
    if isinstance(item, (list, tuple)):
      flat_list.extend(flatten_list(item))
    else:
      flat_list.append(item)

  return flat_list

print(flatten_list([1, 2, 3]))

print(flatten_list([1, [2, 3]]))

print(flatten_list([1, [2], [3], [4, 5], [6, 7, 8], 9]))

print(flatten_list([1, [2], [3], [4, 5], [6, 7, 8], 9, (10), (11, 12), 13]))
