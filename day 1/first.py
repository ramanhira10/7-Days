# Create variables for your name, age, city, and whether you're employed,
# then print them using an # f-string.

name = "Raman"
age = 41
city = "SAS Nagar"
is_employed = True

if is_employed:
  employed = "Yes"
else:
  employed = "No"

print(f"name: {name}, age: {age}, city: {city}, emplyed: {employed}")