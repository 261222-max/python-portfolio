# password_check.py
# A tool for verifying password security standards for accounts

def long_enough(password, minimum=8):
    """True if len(password) >= minimum."""
    return len(password) >= minimum


def differs_from_username(password, username):
    """True if they are not equal."""
    return password != username


def password_ok(password, username):
    """True only if both checks pass."""
    return long_enough(password) and differs_from_username(password, username)

 # The main program for receiving data and accurately printing the result
user_input = input("Username: ")
pass_input = input("Password: ")

if password_ok(pass_input, user_input):
    print("Password accepted.")
else:
    print("Password rejected.")
