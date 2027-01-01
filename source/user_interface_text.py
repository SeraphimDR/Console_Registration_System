BOLD = "\033[1m"
END_BOLD = "\033[0m"

def main_menu() -> None:
    print(
    f"{BOLD}<--- Welcome to the main menu! --->{END_BOLD}\n"
    "Before we continue, you need to register or log into your account. \n"

    "< --------- >\n"
    f"{BOLD}Register a new account{END_BOLD}\n"
    "> (register/reg/r)\n\n"
        
    f"{BOLD}Log in{END_BOLD}\n"
    "> (login/log/l)\n\n"
        
    f"{BOLD}Exit the application{END_BOLD}\n"
    "> (exit/e)\n"
    "< --------- >"
    )

def main_menu_compact() -> None:
    print(
    "< --------- >\n"
    f"{BOLD}Register a new account{END_BOLD}\n"
    "> (register/reg/r)\n\n"
    f"{BOLD}Log in{END_BOLD}\n"
    "> (login/log/l)\n\n"
    f"{BOLD}Exit the application{END_BOLD}\n"
    "> (exit/e)\n"
    "< --------- >"
    )

def registration_menu() -> None:
    print(
    f"{BOLD}<--- Register a new account! ---> {END_BOLD}\n"
    "You need to enter your username, email address and password!\n"
    )

def leave_hint() -> None:
    print(
    f"{BOLD}If you want to go back, write (back/b){END_BOLD}\n"
    )

def authentication_menu() -> None:
    print(
    f"{BOLD}<--- Log in! ---> {END_BOLD}\n"
    "You need to enter your username and password:\n"
    )

def username_req_hint() -> None:
    print(
    "Your username is case-insensitive! (UserNaMe -> username)\n"
    "* It cannot contain spaces or special characters\n"
    "* It must consist of 5–20 characters\n"
    "* It must contain at least 4 letters\n"
    "* It must contain only English letters\n")

def password_req_hint() -> None:
    print(
    f"{BOLD}Your password must contain:{END_BOLD}\n"
    "* At least one digit\n"
    "* At least one uppercase letter\n"
    "* At least one lowercase letter\n"
    "* At least one special character ($, @, #, %)\n"
    "* Must be between 5 and 20 characters long\n"
    "* Must contain only letters of the English alphabet\n"
    "* Your password cannot contain spaces\n"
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