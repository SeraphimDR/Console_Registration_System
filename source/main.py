import authentication
import registration
import user_interface_text


def main() -> None:
    user_interface_text.main_menu()
    while True:
        try:
            user_operation = input("Enter your choice: ").strip().lower()
            if user_operation in ("register", "r", "reg"):
                registration.main()
                continue
            elif user_operation in ("login", "l", "log"):
                authentication.main()
                print("You're fine! Now drink some tee 🍵 with a cat 🐈‍⬛!")
                break
            elif user_operation in ("exit", "e"):
                print("Thank you for using this application. Goodbye!")
                break
            else:
                print("Please enter a valid choice.")
        except ValueError:
            print("Invalid choice. Please try again.")


# Be good!
if __name__ == "__main__":
    main()
