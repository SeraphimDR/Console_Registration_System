import json

from user_interface_text import authentication_menu

""" 
Asks for a username -> checks if our data base contains it ( else: error ) 
Asks for a password -> checks if it's the right password ( else: error )
"""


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
        user_data = is_userdata_valid()
        if user_data:
            print("Successfully logged in...")
            break
        print("Invalid username or password.")


if __name__ == "__main__":
    main()
