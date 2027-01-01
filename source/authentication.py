import json

from user_interface_text import authentication_menu, leave_hint


# Ensures that user nickname and password is correct
def is_userdata_valid(user_nickname: str, user_password: str) -> bool:
    with open("users_info.json", "r", encoding="UTF-8") as file:
        database = json.load(file)
        for username in database["users"]:
            if user_nickname == username["nickname"] and user_password == username["password"]:
                return True
    return False


def main() -> bool | None:
    authentication_menu()
    while True:
        leave_hint()
        user_nickname = input("Enter your username: ")
        return_check = user_nickname.lower().strip()
        match return_check:
            case "b" | "back":
                return True
            case _:
                user_password = input("Enter your password: ")
                if is_userdata_valid(user_nickname, user_password):
                    print("Successfully logged in...")
                    break
                print("Incorrect username or password. Please note that usernames are case-sensitive!")


if __name__ == "__main__":
    main()
