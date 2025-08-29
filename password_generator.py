import random
import string
import pyperclip

def generate_password(length: int) -> str:
    if length < 7:
        raise ValueError("Password length should be at least 6 for better security.")

    # Character pools
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    # Ensure at least one from each category
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest with random choices
    all_chars = lower + upper + digits + symbols
    password += random.choices(all_chars, k=length - 4)

    # Shuffle to avoid predictable patterns
    random.shuffle(password)

    final_password = ''.join(password)

    # Copy to clipboard
    pyperclip.copy(final_password)

    return final_password


if __name__ == "__main__":
    try:
        length = int(input("Enter desired password length: "))
        password = generate_password(length)
        print(f"\n✅ Your Strong Password: {password}")
        print("📋 Password has been copied to clipboard!")
    except ValueError as e:
        print(f"Error: {e}")
