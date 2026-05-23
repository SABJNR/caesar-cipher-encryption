# ============================================
# PROJECT 2: Basic Encryption & Decryption
# Caesar Cipher - DecodeLabs Batch 2026
# ============================================

def encrypt(text, shift):
    """
    Encrypts text using Caesar Cipher.
    Formula: E(x) = (x + n) % 26
    - Preserves case (upper/lower)
    - Skips spaces and punctuation (edge cases handled)
    """
    result = ""

    for char in text:
        # Uppercase letters
        if char.isupper():
            x = ord(char) - 65          # Convert to 0-25
            encrypted = (x + shift) % 26  # Apply shift with wrap
            result += chr(encrypted + 65) # Convert back to letter

        # Lowercase letters
        elif char.islower():
            x = ord(char) - 97
            encrypted = (x + shift) % 26
            result += chr(encrypted + 97)

        # Spaces, numbers, symbols — leave unchanged
        else:
            result += char

    return result


def decrypt(text, shift):
    """
    Decrypts Caesar Cipher text.
    Formula: D(x) = (x - n) % 26
    Symmetric encryption: same key locks and unlocks.
    """
    result = ""

    for char in text:
        if char.isupper():
            x = ord(char) - 65
            decrypted = (x - shift) % 26
            result += chr(decrypted + 65)

        elif char.islower():
            x = ord(char) - 97
            decrypted = (x - shift) % 26
            result += chr(decrypted + 97)

        else:
            result += char

    return result


def show_alphabet_map(shift):
    """Shows how each letter maps after the shift."""
    print("\n🔡 ALPHABET SHIFT MAP:")
    plain  = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cipher = "".join(chr((ord(c) - 65 + shift) % 26 + 65) for c in plain)
    print(f"   Plain : {' '.join(plain)}")
    print(f"   Cipher: {' '.join(cipher)}")


def main():
    print("=" * 55)
    print("   🔐 CAESAR CIPHER TOOL - DecodeLabs Batch 2026")
    print("=" * 55)

    while True:
        print("\n📋 MENU:")
        print("   1. Encrypt a message")
        print("   2. Decrypt a message")
        print("   3. Show alphabet shift map")
        print("   4. Quit")

        choice = input("\nChoose an option (1-4): ").strip()

        if choice == "1":
            text  = input("Enter text to encrypt: ")
            shift = int(input("Enter shift key (e.g. 3): "))

            encrypted = encrypt(text, shift)

            print("\n" + "=" * 55)
            print(f"   📝 Original  : {text}")
            print(f"   🔒 Encrypted : {encrypted}")
            print(f"   🔑 Shift Key : {shift}")
            print("=" * 55)

        elif choice == "2":
            text  = input("Enter text to decrypt: ")
            shift = int(input("Enter shift key used to encrypt: "))

            decrypted = decrypt(text, shift)

            print("\n" + "=" * 55)
            print(f"   🔒 Encrypted : {text}")
            print(f"   📝 Decrypted : {decrypted}")
            print(f"   🔑 Shift Key : {shift}")
            print("=" * 55)

        elif choice == "3":
            shift = int(input("Enter shift key to visualize: "))
            show_alphabet_map(shift)

        elif choice == "4":
            print("\n👋 Exiting. Keep your data encrypted!")
            break

        else:
            print("⚠️  Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
