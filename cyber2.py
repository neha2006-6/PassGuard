import re

def password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r'[A-Z]', password):
        score += 1
    if re.search(r'[0-9]', password):
        score += 1
    if re.search(r'[@$!%*?&]', password):
        score += 1

    return score


# Take input
password = input("Enter password: ")

# Call function
score = password_strength(password)

# Output result
if score == 4:
    print("Strong Password 💪")
elif score == 3:
    print("Medium Password ⚠️")
else:
    print("Weak Password ❌")