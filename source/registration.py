import json

from email_validator import EmailNotValidError, validate_email
from user_interface_text import (  # UI text menu
    leave_hint,
    password_req_hint,
    registration_menu,
    username_req_hint,
)


# Checks whether the database file exists, if it doesn't, creates it
def is_file_exists() -> bool:
    data = {"users": []}
    try:
        with open("users_info.json", "x", encoding="UTF-8") as file:
            print("No database was found. Creating a new one...")
            json.dump(data, file, indent=4)
            return True
    except FileExistsError:
        return False


# Checks whether a user's username exists in our database
def is_user_exists(username: str) -> bool:
    all_usernames: set[str] = set()
    with open("users_info.json", "r", encoding="UTF-8") as file:
        users_info = json.load(file)
        for usernames in users_info["users"]:
            get_usernames = usernames["nickname"]
            all_usernames.add(get_usernames)
        return username in all_usernames


# Checks whether the user's email address exists in our database
def is_email_exists(email: str) -> bool:
    all_emails: set[str] = set()
    with open("users_info.json", "r", encoding="UTF-8") as file:
        users_info = json.load(file)
        for user_email in users_info["users"]:
            get_user_email = user_email["email"]
            all_emails.add(get_user_email)
        return email in all_emails


# Checks whether the username meets the specified requirements
def username_req_check(username: str) -> tuple[str, bool]:
    upd_username = username.strip().lower()
    char_number: int = 0
    for char in upd_username:
        if char.isascii() and char.isalpha():  # Checks if the username has a min. letters
            char_number += 1
    if char_number <= 3:
        return "username_char_number_error", False
    if len(upd_username) < 5 or len(upd_username) > 20:
        return "username_len_error", False
    for char in upd_username:
        if ord(char) < 48 or (57 < ord(char) < 97) or ord(char) > 122:  # Checks ASCII values if there's any symbols
            return "username_symbol_error", False
    return upd_username, True
# NOTE: keep in sync with username_error_handler (user_checks, messages)

# Error Handling and Display
def username_error_handler(username: tuple[str, bool]) -> str | None:
    username_result_text, username_status = username
    if username_result_text == "username_len_error" and not username_status:
        print("Your username is not in range of 5-20")
        return None
    elif username_result_text == "username_symbol_error" and not username_status:
        print("Your username contains special characters or you are not using english alphabet letters")
        return None
    elif username_result_text == "username_char_number_error" and not username_status:
        print("Your username must contain at least 4 english letters")
        return None
    return username_result_text


def is_username_suitable(username: str) -> bool:
    while True:
        conformation = input(f"Your username would be: {username}\n"
                             f"Are you sure you want to continue? ( y/n ): ").lower().strip()
        if conformation in ("y", "yes", "n", "no"):
            return conformation in ("y", "yes")
        print("Please enter yes or no")


# Checks email requirements
def email_req_check(user_email: str) -> tuple[str, bool]:
    try:
        email_normalized = validate_email(user_email, check_deliverability=True)
        return email_normalized.normalized, True
    except EmailNotValidError as e:
        return str(e), False


def is_email_suitable(email: str) -> bool:
    while True:
        conformation = (
            input(f"Your email address would be: {email}\n"
                  f"Are you sure you want to continue? ( y/n ): ").lower().strip())
        if conformation in ("y", "yes", "n", "no"):
            return conformation in ("y", "yes")
        print("Please enter yes or no")


# Checks pass req. by using ASCII numbers
def password_req_check(user_password: str) -> set[str]:
    is_pass_not_english: bool = False
    checks: set[str] = set()
    if 5 <= len(user_password) <= 20:  # Length check
        checks.add("password_length_check")
    for char in user_password:
        if (
            ord(char) in range(33, 48)
            or ord(char) in range(58, 65)
            or ord(char) in range(91, 97)
            or ord(char) in range(123, 127)
        ):  # Checks only for special characters
            checks.add("password_symbol_check")
        elif ord(char) in range(48, 58):  # Checking for the presence of numbers
            checks.add("password_number_check")
        elif ord(char) in range(65, 91):  # Checking for an uppercase letter
            checks.add("password_big_char_check")
        elif ord(char) in range(97, 123):  # Checking for a lowercase letter
            checks.add("password_small_char_check")
        else:
            is_pass_not_english = True
    if is_pass_not_english:
        pass
    else:
        checks.add("password_char_check")
    return checks
# NOTE: keep in sync with password_error_handler (user_checks, messages)


# Handles and displays errors
def password_error_handler(successfully_passed_checks: set[str]) -> list[str]:
    user_checks: set[str] = {
        "password_small_char_check",
        "password_number_check",
        "password_length_check",
        "password_big_char_check",
        "password_symbol_check",
        "password_char_check",
    }
    checks_diff: set[str] = user_checks - successfully_passed_checks
    error_msg: list[str] = []
    if "password_length_check" in checks_diff:
        error_msg.append("* Your password is not in range of 5-20\n")
    if "password_symbol_check" in checks_diff:
        error_msg.append("* Your password must contain at least one special characters\n")
    if "password_number_check" in checks_diff:
        error_msg.append("* Your password must contain at least 1 number\n")
    if "password_big_char_check" in checks_diff:
        error_msg.append("* Your password must contain at least one big letter\n")
    if  "password_small_char_check" in checks_diff:
        error_msg.append("* Your password must contain at least 1 small letter\n")
    if "password_char_check" in checks_diff:
        error_msg.append("* Your password most likely contains letters from other languages\n")
    return error_msg


def password_repeat(password: str) -> bool:
    user_password_repeat = input("Please enter your password again: ").strip()
    return user_password_repeat == password


def main() -> str | None:
    registration_menu()
    username_req_hint()
    is_file_exists()
    while True:
        leave_hint()
        username = input("Enter your username: ").strip().lower()
        match username:
            case "b" | "back":
                return "user_registration_return"
            case _:
                username_checked = username_error_handler(username_req_check(username))
                if username_checked is None:
                    continue  # Explanation of the error in the username_error_handler function
                elif is_user_exists(username_checked):
                    print("Your username is already taken")
                    continue
                if not is_username_suitable(username_checked):  # asks if the user wants to repeat this module
                    continue
                break

    while True:
        email_result, email_status = email_req_check(input("Enter your email address: ").lower())
        if not email_status:
            print(email_result)
            continue
        if is_email_exists(email_result):
            print("Your email is already registered")
            continue
        if not is_email_suitable(email_result):
            continue
        break

    password_req_hint()
    while True:
        user_password = input("Enter your password: ").strip()
        errors = password_error_handler(password_req_check(user_password))
        if any(errors):
            print("Your password contains the next problems: \n", *errors)
            continue  # Explanation of the error in the password_error_handler function
        break
    while True:
        if password_repeat(user_password):
            break
        print("Passwords do not match")

    with open("users_info.json", "r+", encoding="UTF-8") as file:
        users_accounts = json.load(file)
        new_user = {
            "nickname": username,
            "email": email_result,
            "password": user_password,
        }
        users_accounts["users"].append(new_user)
        file.seek(0)
        json.dump(users_accounts, file, indent=4)
        print("You have successfully registered!")
        return None


if __name__ == "__main__":
    main()
