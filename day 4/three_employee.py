# Ask the user for three employee names and save them to employees.json as a list.

import json

employees = []

for i in range(3):
  employee_name = input("Enter the name of employee: ")
  employees.append(employee_name)

employees_json = {
  "employees_list": employees
}

with open("employees.json", "w") as employee_file:
  json.dump(employees_json, employee_file, indent=2)

with open("employees.json", "r") as e_f:
  emps = json.load(e_f)

print(emps["employees_list"])