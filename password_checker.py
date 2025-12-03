import math

common_passwords = [
    "password", "123456", "qwerty", "111111", "letmein",
    "12345678", "football", "iloveyou", "admin", "welcome"
]

def password_entropy(password):
    charset = 0
    if any(c.islower() for c in password): charset += 26
    if any(c.isupper() for c in password): charset += 26
    if any(c.isdigit() for c in password): charset += 10
    if any(c in "!@#$%^&*()-_=+[]{};:,.<>?/" for c in password): charset += 32

    if charset == 0:
        return 0

    return round(len(password) * math.log2(charset), 2)

def check_strength(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Too short: use at least 8 characters.")

    if any(c.islower() for c in password) and any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("❌ Use both uppercase and lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("❌ Add numbers to increase strength.")

    if any(c in "!@#$%^&*()-_=+[]{};:,.<>?/" for c in password):
        score += 1
    else:
        feedback.append("❌ Add special characters (e.g. !,$,%).")

    if password.lower() in common_passwords:
        feedback.append("❌ This is a common password — very weak.")

    entropy_val = password_entropy(password)

    if score >= 5:
        strength = "🔒 Very Strong"
    elif score == 4:
        strength = "🟢 Strong"
    elif score == 3:
        strength = "🟡 Medium"
    else:
        strength = "🔴 Weak"

    return strength, entropy_val, feedback


def main():
    pwd = input("Enter a password to check: ")
    strength, entropy_val, messages = check_strength(pwd)

    print("\nPassword Strength:", strength)
    print(f"Entropy: {entropy_val} bits")

    if messages:
        print("\nImprovements:")
        for m in messages:
            print(" -", m)
    else:
        print("\nLooks good! No improvements needed.")


if __name__ == "__main__":
    main()