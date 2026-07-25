# Read employees.json and print each employee's name.

import json

with open("employees.json", "r") as json_file_content:
  employee_contents = json.load(json_file_content)

for employee in employee_contents["employees_list"]:
  print(employee)

