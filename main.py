import argparse
import secrets
import string


def ask_number(prompt, default, minimum):
    while True:
        answer = input(f"{prompt} [{default}]: ").strip()
        if answer == "":
            return default

        try:
            number = int(answer)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if number < minimum:
            print(f"Please enter a number of at least {minimum}.")
            continue

        return number


def ask_yes_no(prompt, default=True):
    default_text = "Y/n" if default else "y/N"

    while True:
        answer = input(f"{prompt} ({default_text}): ").strip().lower()
        if answer == "":
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False

        print("Please enter y or n.")


def build_character_set(include_uppercase, include_numbers, include_symbols):
    character_set = string.ascii_lowercase
    required_characters = [secrets.choice(string.ascii_lowercase)]

    if include_uppercase:
        character_set += string.ascii_uppercase
        required_characters.append(secrets.choice(string.ascii_uppercase))

    if include_numbers:
        character_set += string.digits
        required_characters.append(secrets.choice(string.digits))

    if include_symbols:
        character_set += string.punctuation
        required_characters.append(secrets.choice(string.punctuation))

    return character_set, required_characters


def generate_password(length, include_uppercase=True, include_numbers=True, include_symbols=True):
    character_set, required_characters = build_character_set(
        include_uppercase,
        include_numbers,
        include_symbols,
    )

    if length < len(required_characters):
        length = len(required_characters)

    password = required_characters[:]
    password.extend(secrets.choice(character_set) for _ in range(length - len(password)))

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def parse_args():
    parser = argparse.ArgumentParser(description="Generate a secure password.")
    parser.add_argument("-l", "--length", type=int, default=None, help="Password length")
    parser.add_argument("--no-uppercase", action="store_true", help="Do not include uppercase letters")
    parser.add_argument("--no-numbers", action="store_true", help="Do not include numbers")
    parser.add_argument("--no-symbols", action="store_true", help="Do not include symbols")
    return parser.parse_args()


def main():
    args = parse_args()

    print("Password Generator")
    print("------------------")

    if args.length is None:
        length = ask_number("Enter password length", default=12, minimum=4)
        include_uppercase = ask_yes_no("Include uppercase letters", default=True)
        include_numbers = ask_yes_no("Include numbers", default=True)
        include_symbols = ask_yes_no("Include symbols", default=True)
    else:
        if args.length < 4:
            raise ValueError("Password length must be at least 4.")

        length = args.length
        include_uppercase = not args.no_uppercase
        include_numbers = not args.no_numbers
        include_symbols = not args.no_symbols

    password = generate_password(
        length,
        include_uppercase=include_uppercase,
        include_numbers=include_numbers,
        include_symbols=include_symbols,
    )

    print(f"\nYour password is: {password}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCancelled.")
    except EOFError:
        print("\nInput was closed before the program finished.")
    except ValueError as error:
        print(f"\nError: {error}")
