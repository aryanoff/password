import secrets
import string


def get_yes_no(prompt, default=True):
    while True:
        answer = input(prompt).strip().lower()
        if answer == "":
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y for yes or n for no.")


def get_password_length():
    while True:
        try:
            answer = input("Enter password length (minimum 4): ").strip()
            length = int(answer)
            if length < 4:
                print("Password length should be at least 4.")
                continue
            return length
        except ValueError:
            print("Please enter a valid number.")


def generate_password(length, use_uppercase, use_numbers, use_symbols):
    characters = string.ascii_lowercase
    required_characters = [secrets.choice(string.ascii_lowercase)]

    if use_uppercase:
        characters += string.ascii_uppercase
        required_characters.append(secrets.choice(string.ascii_uppercase))

    if use_numbers:
        characters += string.digits
        required_characters.append(secrets.choice(string.digits))

    if use_symbols:
        characters += string.punctuation
        required_characters.append(secrets.choice(string.punctuation))

    remaining_length = length - len(required_characters)
    password = required_characters + [
        secrets.choice(characters) for _ in range(remaining_length)
    ]
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def main():
    print("Password Generator")
    print("------------------")

    length = get_password_length()
    use_uppercase = get_yes_no("Include uppercase letters? (Y/n): ")
    use_numbers = get_yes_no("Include numbers? (Y/n): ")
    use_symbols = get_yes_no("Include symbols? (Y/n): ")

    password = generate_password(length, use_uppercase, use_numbers, use_symbols)
    print(f"\nYour password is: {password}")
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram stopped.")
    except EOFError:
        print("\nNo input received. Program stopped.")
