def main_menu() -> None:
    print(
        "<--- Welcome to the main menu! ---> \n"
        "Before we continue, you need to register or log into your account. \n"

        "< --------- >\n"

        "Register a new account -> (register/reg/r)\n"
        "Log in -> (login/log/l)\n"
        "Exit the application -> (exit/e)\n\n"

        "< --------- >"
    )

def registration_menu() -> None:
    print(
        "<--- Register a new account! ---> \n"
        "You need to enter your username and email address and password!\n"
    )


def authentication_menu() -> None:
    print(
        "<--- Log in! ---> \n"
        "You need to enter your username and password:\n"
    )

def username_req_hint() -> None:
    print("Your username is case sensitive! ( UserNaMe -> username )\n"
          "* It can't contain spaces and special characters\n"
          "* It must contain from 5 to 20 characters in it\n"
          "* It must contain at least 4 letters\n"
          "* It must contain only english characters")

def password_req_hint() -> None:
    print("Your password must have:\n"
          "* At least one number\n"
          "* At least one uppercase letter\n"
          "* At least one lowercase letter\n"
          "* At least one special character ($, @, #, %)\n"
          "* Be between 5 and 20 characters in length\n"
          "* Must contain only english alphabet characters\n"
          "* You password cannot contain spaces")

def main() -> None:
    main_menu()
    print("------------------\n")
    registration_menu()
    print("------------------\n")
    authentication_menu()
    print("------------------\n")
    username_req_hint()
    print("------------------\n")
    password_req_hint()

if __name__ == "__main__":
    main()