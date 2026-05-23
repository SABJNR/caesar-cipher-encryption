# ============================================
# PROJECT 1: Password Strength Checker
# DecodeLabs Cybersecurity - Batch 2026
# ============================================

import re

def check_password_strength(password):
    """
    Evaluates password strength based on:
    - Length
    - Uppercase letters
    - Lowercase letters
    - Numbers
    - Special symbols
    """
    score = 0
    feedback = []

    # --- Rule 1: Length Check ---
    if len(password) < 8:
        feedback.append("❌ Too short! Must be at least 8 characters.")
    elif len(password) >= 12:
        score += 2
        feedback.append("✅ Great length (12+ characters).")
    else:
        score += 1
        feedback.append("⚠️  Acceptable length (8-11 characters). Longer is stronger.")

    # --- Rule 2: Uppercase Letters ---
    if any(char.isupper() for char in password):
        score += 1
        feedback.append("✅ Contains uppercase letters.")
    else:
        feedback.append("❌ Missing uppercase letters (A-Z).")

    # --- Rule 3: Lowercase Letters ---
    if any(char.islower() for char in password):
        score += 1
        feedback.append("✅ Contains lowercase letters.")
    else:
        feedback.append("❌ Missing lowercase letters (a-z).")

    # --- Rule 4: Numbers ---
    if any(char.isdigit() for char in password):
        score += 1
        feedback.append("✅ Contains numbers.")
    else:
        feedback.append("❌ Missing numbers (0-9).")

    # --- Rule 5: Special Symbols ---
    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]", password):
        score += 1
        feedback.append("✅ Contains special symbols (!@#$ etc.).")
    else:
        feedback.append("❌ Missing special symbols (!@#$...).")

    # --- Strength Classification ---
    if score <= 2:
        strength = "🔴 WEAK"
    elif score <= 4:
        strength = "🟡 MEDIUM"
    else:
        strength = "🟢 STRONG"

    return strength, score, feedback


def main():
    print("=" * 50)
    print("   🔐 PASSWORD STRENGTH CHECKER - DecodeLabs")
    print("=" * 50)

    while True:
        password = input("\nEnter a password to check (or 'quit' to exit): ")

        if password.lower() == 'quit':
            print("\n👋 Exiting. Stay secure!")
            break

        strength, score, feedback = check_password_strength(password)

        print(f"\n📊 RESULTS FOR: {'*' * len(password)}")
        print(f"   Strength : {strength}")
        print(f"   Score    : {score}/6")
        print("\n📋 DETAILED FEEDBACK:")
        for line in feedback:
            print(f"   {line}")
        print("-" * 50)


if __name__ == "__main__":
    main()
