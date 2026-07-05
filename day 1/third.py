# Create a dictionary with your profile (name, experience, city)
# and print all key-value pairs.

profile = {
  "name": "Raman",
  "experience": 18,
  "city": "SAS Nagar"
}

for key, value in profile.items():
  print(f"key: {key}, value: {value}, {key}: {value}")