# main.py
# Main entry point of Firewall Rules Documentation project

from firewall_rules import display_rules, add_rule
from search_rules import search_menu
from report import save_report


def main():
    """Main menu function to run the program."""

    while True:
        print("\n==============================")
        print(" Firewall Rules Documentation")
        print("==============================")
        print("1. View Sample Firewall Rules")
        print("2. Add New Firewall Rule")
        print("3. Search Firewall Rule")
        print("4. Save Rules to File")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            display_rules()

        elif choice == "2":
            add_rule()

        elif choice == "3":
            search_menu()

        elif choice == "4":
            save_report()

        elif choice == "5":
            print("\nThank you for using Firewall Rules Documentation.")
            break

        else:
            print("Invalid choice! Please select a valid option.")


# Run the program
if __name__ == "__main__":
    main()