import json

username = input("Username: ")
password = input("Password: ")

# Load existing users
try:
    file = open("users.json", "r")
    data = json.load(file)
    file.close()
except:
    data = {}

# Add new user
data[username] = password

# Save users
file = open("users.json", "w")
json.dump(data, file, indent=4)
file.close()

print("User saved successfully!")
