import json

try:
  with open("employee.json", "r") as file:
    employee = json.load(file)

    print(employee["name"])

except FileNotFoundError:
  print("The file does not exist.")

except json.JSONDecodeError:
  print("The file contains invalid JSON.")

except KeyError:
  print("The expected key is missing.")