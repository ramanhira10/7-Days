'''
Ask the user for their age and print:

"Child" if age < 13
"Teenager" if age is between 13 and 19
"Adult" otherwise
'''

age = int(input("Raman, Enter Aarush's age and see his stage: "))
stage = ""

if age < 13:
  stage = "Child"
elif age > 13 and age < 20:
  stage = "Teenager"
else:
  stage = "Adult"

print(f"Your son Aarush is {stage}")