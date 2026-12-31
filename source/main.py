import authentication
import registration
import user_interface_text


def main() -> None:
    user_interface_text.main_menu()
    while True:
        user_operation = input("Enter your choice: ").strip().lower()
        match user_operation:
            case "register" | "r" | "reg":
                registration.main()
                user_interface_text.main_menu_compact()
                continue
            case "login" | "l" | "log":
                if authentication.main():
                    user_interface_text.main_menu_compact()
                    continue
                print("You're fine! Now drink some tee 🍵 with a cat 🐈‍⬛!")
                break
            case "exit" | "e":
                print("Thank you for using this application. Goodbye!")
                break
            case _:
                print("Please enter a valid choice.")
                continue

if __name__ == "__main__":
    main()
