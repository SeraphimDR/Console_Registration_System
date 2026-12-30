import json

from user_interface_text import authentication_menu


# Ensures that user nickname and password is correct
def is_userdata_valid() -> bool:
    user_nickname = input("Enter your username: ")
    with open("users_info.json", "r", encoding="UTF-8") as file:
        database = json.load(file)
        for username in database["users"]:
            if user_nickname == username["nickname"]:
                user_password = input("Enter your password: ")
                if user_password == username["password"]:
                    return True
    return False


def main() -> None:
    authentication_menu()
    while True:
        if is_userdata_valid():
            print("Successfully logged in...")
            break
        print("Incorrect username or password. Please note that usernames are case-sensitive!")


if __name__ == "__main__":
    main()
