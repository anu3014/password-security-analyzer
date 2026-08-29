import re
import math


def analyze_password(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add at least one number.")

    # Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    # Check common passwords
    common_passwords = [
        "password",
        "123456",
        "12345678",
        "qwerty",
        "admin"
    ]

    is_common = password.lower() in common_passwords

    if is_common:
        score = 0
        suggestions.append("This is a commonly used password.")

    # Calculate simple entropy
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26

    if re.search(r"[A-Z]", password):
        pool += 26

    if re.search(r"[0-9]", password):
        pool += 10

    if re.search(r"[^A-Za-z0-9]", password):
        pool += 32

    if pool > 0:
        entropy = round(
            len(password) * math.log2(pool),
            2
        )
    else:
        entropy = 0

    # Decide password strength
    if score <= 2:
        strength = "Weak"

    elif score <= 4:
        strength = "Medium"

    else:
        strength = "Strong"

    return {
        "score": score,
        "strength": strength,
        "entropy": entropy,
        "suggestions": suggestions
    }