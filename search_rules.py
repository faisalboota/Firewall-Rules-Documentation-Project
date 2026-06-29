# search_rules.py
# This file contains functions to search firewall rules.

from firewall_rules import firewall_rules


def search_by_rule_id():
    """Search firewall rule by Rule ID."""

    rule_id = input("\nEnter Rule ID: ")

    found = False

    for rule in firewall_rules:
        if rule["id"] == rule_id:
            print("\n========== Rule Found ==========")
            print("Rule ID     :", rule["id"])
            print("Protocol    :", rule["protocol"])
            print("Port        :", rule["port"])
            print("Action      :", rule["action"])
            print("Description :", rule["description"])
            print("================================")
            found = True
            break

    if not found:
        print("\nNo firewall rule found.")


def search_by_port():
    """Search firewall rule by Port Number."""

    port = input("\nEnter Port Number: ")

    found = False

    for rule in firewall_rules:
        if rule["port"] == port:
            print("\n========== Rule Found ==========")
            print("Rule ID     :", rule["id"])
            print("Protocol    :", rule["protocol"])
            print("Port        :", rule["port"])
            print("Action      :", rule["action"])
            print("Description :", rule["description"])
            print("================================")
            found = True

    if not found:
        print("\nNo firewall rule found.")


def search_by_protocol():
    """Search firewall rule by Protocol."""

    protocol = input("\nEnter Protocol (TCP/UDP/ICMP): ").upper()

    found = False

    for rule in firewall_rules:
        if rule["protocol"].upper() == protocol:
            print("\n========== Rule Found ==========")
            print("Rule ID     :", rule["id"])
            print("Protocol    :", rule["protocol"])
            print("Port        :", rule["port"])
            print("Action      :", rule["action"])
            print("Description :", rule["description"])
            print("--------------------------------")
            found = True

    if not found:
        print("\nNo firewall rule found.")


def search_menu():
    """Display search menu."""

    while True:
        print("\n==========================")
        print(" Search Firewall Rule")
        print("==========================")
        print("1. Search by Rule ID")
        print("2. Search by Port Number")
        print("3. Search by Protocol")
        print("4. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            search_by_rule_id()

        elif choice == "2":
            search_by_port()

        elif choice == "3":
            search_by_protocol()

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please try again.")