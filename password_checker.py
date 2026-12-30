import getpass
import string

password = getpass.getpass("Enter a password to check: ")

score = 0
tips = []

if len(password) >= 12:
    score += 1
else:
    tips.append("Use at least 12 characters.")

if any(c.isupper() for c in password):
    score += 1
else:
    tips.append("Add an uppercase letter.")

if any(c.islower() for c in password):
    score += 1
else:
    tips.append("Add a lowercase letter.")

if any(c.isdigit() for c in password):
    score += 1
else:
    tips.append("Add a number.")

if any(c in string.punctuation for c in password):
    score += 1
else:
    tips.append("Add a symbol like !, @, or #.")
  
try:
    with open("common_passwords.txt") as file:
        common = [line.strip().lower() for line in file]
except FileNotFoundError:
    common = []

if password.lower() in common:
    score = 0
    tips.append("This is a common password. Choose something unique.")

if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Medium"
else:
    strength = "Strong"

print(f"Strength: {strength} ({score}/5)")
for tip in tips:
    print("-", tip)
