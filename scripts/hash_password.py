"""Generate a password hash for DASH_PASS_HASH in .env."""

import getpass

from werkzeug.security import generate_password_hash


def main():
    password = getpass.getpass("New dashboard password: ")
    confirm = getpass.getpass("Confirm password: ")

    if not password:
        print("Password cannot be empty.")
        return
    if password != confirm:
        print("Passwords do not match.")
        return

    print("\nPaste this into .env (keep the single quotes):")
    print(f"DASH_PASS_HASH='{generate_password_hash(password)}'")


if __name__ == "__main__":
    main()
