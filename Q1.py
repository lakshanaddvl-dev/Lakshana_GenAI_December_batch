# Question 1: Username Validation System
# Accept username from the user
username = input("Enter your username: ")

# Remove leading and trailing spaces
clean_username = username.strip()

# Check username validation rules
if clean_username == "":
    print("Invalid username: Username must not contain only spaces.")

elif len(clean_username) < 5:
    print("Invalid username: Username must contain at least 5 characters.")

elif clean_username.lower() == "admin":
    print('Invalid username: Username must not be "admin".')

else:
    print("Valid username.")