# firewall_rules.py
# This file contains sample firewall rules and functions
# to display and add firewall rules.

# Sample firewall rules
firewall_rules = [
    {
        "id": "1",
        "protocol": "TCP",
        "port": "80",
        "action": "Allow",
        "description": "HTTP Traffic"
    },
    {
        "id": "2",
        "protocol": "TCP",
        "port": "443",
        "action": "Allow",
        "description": "HTTPS Traffic"
    },
    {
        "id": "3",
        "protocol": "TCP",
        "port": "22",
        "action": "Allow",
        "description": "SSH Access"
    },
    {
        "id": "4",
        "protocol": "ICMP",
        "port": "All",
        "action": "Block",
        "description": "Disable Ping"
    }
]


def display_rules():
    """Display all firewall rules."""

    print("\n==============================================================")
    print("                SAMPLE FIREWALL RULES")
    print("==============================================================")
    print("{:<10} {:<10} {:<10} {:<10} {}".format(
        "Rule ID", "Protocol", "Port", "Action", "Description"))
    print("-" * 65)

    for rule in firewall_rules:
        print("{:<10} {:<10} {:<10} {:<10} {}".format(
            rule["id"],
            rule["protocol"],
            rule["port"],
            rule["action"],
            rule["description"]
        ))

    print("-" * 65)


def add_rule():
    """Add a new firewall rule."""

    print("\nAdd New Firewall Rule")

    rule_id = input("Enter Rule ID: ")
    protocol = input("Enter Protocol (TCP/UDP/ICMP): ").upper()
    port = input("Enter Port Number: ")

    while True:
        action = input("Enter Action (Allow/Block): ").capitalize()

        if action == "Allow" or action == "Block":
            break

        print("Invalid action! Please enter Allow or Block.")

    description = input("Enter Description: ")

    new_rule = {
        "id": rule_id,
        "protocol": protocol,
        "port": port,
        "action": action,
        "description": description
    }

    firewall_rules.append(new_rule)

    print("\nFirewall rule added successfully!")