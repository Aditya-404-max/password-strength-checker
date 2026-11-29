# Password Strength Checker

SPECIAL_CHARS = "!@#$%^&*()-_=+[]{};:,.<>?/"
COMMON_PASSWORDS = ["password", "123456", "qwerty", "abc123", "letmein", "admin"]

def check_password(password):
    score = 0
    problems = []

    # 1. Length check
    if len(password) >= 8:
        score += 1
    else:
        problems.append("Password must be at least 8 characters long")

    # 2. Capital letter check
    if any(ch.isupper() for ch in password):
        score += 1
    else:
        problems.append("Add at least one capital letter (A-Z)")

    # 3. Small letter check
    if any(ch.islower() for ch in password):
        score += 1
    else:
        problems.append("Add at least one small letter (a-z)")

    # 4. Number check
    if any(ch.isdigit() for ch in password):
        score += 1
    else:
        problems.append("Add at least one number (0-9)")

    # 5. Special character check
    if any(ch in SPECIAL_CHARS for ch in password):
        score += 1
    else:
        problems.append("Add at least one special character (!@#$...)")

    # 6. Common password check
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        problems.append("This password is very common")

    return score, problems


def get_label(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def main():
    print("=== Password Strength Checker ===")
    password = input("Enter your password: ")

    score, problems = check_password(password)
    label = get_label(score)

    print(f"\nScore: {score}/5")
    print(f"Strength: {label}")

    if problems:
        print("\nSuggestions to improve:")
        for p in problems:
            print(f"- {p}")
    else:
        print("\nGreat! Your password is strong.")


if __name__ == "__main__":
    main()