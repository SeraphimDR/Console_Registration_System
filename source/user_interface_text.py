BOLD = "\033[1m"
END_BALD = "\033[0m"

def main_menu() -> None:
    print(
        f"{BOLD}<--- Welcome to the main menu! --->{END_BALD}\n"
        "Before we continue, you need to register or log into your account. \n"

        "< --------- >\n"
        f"{BOLD}Register a new account{END_BALD}\n"
        "> (register/reg/r)\n\n"
        
        f"{BOLD}Log in{END_BALD}\n"
        "> (login/log/l)\n\n"
        
        f"{BOLD}Exit the application{END_BALD}\n"
        "> (exit/e)\n"
        "< --------- >"
    )

def main_menu_compact() -> None:
    print(
        "< --------- >\n"
        f"{BOLD}Register a new account{END_BALD}\n"
        "> (register/reg/r)\n\n"
        f"{BOLD}Log in{END_BALD}\n"
        "> (login/log/l)\n\n"
        f"{BOLD}Exit the application{END_BALD}\n"
        "> (exit/e)\n"
        "< --------- >"
    )

def registration_menu() -> None:
    print(
        f"{BOLD}<--- Register a new account! ---> {END_BALD}\n"
        "You need to enter your username, email address and password!\n"
    )

def leave_hint() -> None:
    print(
        f"{BOLD}If you want to go back, write (back/b){END_BALD}\n"
    )

def authentication_menu() -> None:
    print(
        f"{BOLD}<--- Log in! ---> {END_BALD}\n"
        "You need to enter your username and password:\n"
    )

def username_req_hint() -> None:
    print("Your username is case sensitive! ( UserNaMe -> username )\n"
          "* It can't contain spaces and special characters\n"
          "* It must contain from 5 to 20 characters in it\n"
          "* It must contain at least 4 letters\n"
          "* It must contain only english letters\n")

def password_req_hint() -> None:
    print(
        f"{BOLD}Your password must have:{END_BALD}\n"
          "* At least a one number\n"
          "* At least a one uppercase letter\n"
          "* At least a one lowercase letter\n"
          "* At least a one special character ($, @, #, %)\n"
          "* Be between 5 and 20 characters in length\n"
          "* Must contain only english alphabet characters\n"
          "* You password cannot contain spaces\n"
    )

def main() -> None:
    main_menu()
    print("\n------------------\n")
    registration_menu()
    print("\n------------------\n")
    authentication_menu()
    print("\n------------------\n")
    username_req_hint()
    print("\n------------------\n")
    password_req_hint()

if __name__ == "__main__":
    main()