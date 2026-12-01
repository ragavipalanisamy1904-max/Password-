import string

password = input("Enter your password: ")

score = 0

if len(password) >= 8:
    score += 1
else:
    print("Password should contain at least 8 characters.")

if any(char.isupper() for char in password):
    score += 1
else:
    print("Add at least one uppercase letter.")

if any(char.islower() for char in password):
    score += 1
else:
    print("Add at least one lowercase letter.")

if any(char.isdigit() for char in password):
    score += 1
else:
    print("Add at least one number.")

if any(char in string.punctuation for char in password):
    score += 1
else:
    print("Add at least one special character.")

if score == 5:
    print("Strong Password!")
elif score >= 3:
    print("Medium Password!")
else:
    print("Weak Password!")

print("Password score:", score, "/5")
