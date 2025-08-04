import re

def password_strength(password):
    score = 0
    suggestions = []

    # Check length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Password should be at least 8 characters long")

    # Check for uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Password should contain at least one uppercase letter")

    # Check for lowercase letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Password should contain at least one lowercase letter")

    # Check for numeric digit
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Password should contain at least one numeric digit")

    # Check for special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Password should contain at least one special character (!@#$%^&*(),.?\":{}|<>)")

    # Strength feedback
    if score == 5:
        strength = "Very Strong"
    elif score >= 3:
        strength = "Strong"
    elif score >= 1:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength, suggestions

password = input("Input a password: ")
strength, suggestions = password_strength(password)
print(f"Password Strength: {strength}")
if suggestions:
    print("Suggestions for improvement:")
    for suggestion in suggestions:
        print("- " + suggestion)

