# report.py
# This file is responsible for saving firewall rules into a report file.

import os
from datetime import datetime
from firewall_rules import firewall_rules


def save_report():
    """Save all firewall rules into a text file report."""

    # Create reports folder if it does not exist
    if not os.path.exists("reports"):
        os.makedirs("reports")

    file_path = "reports/firewall_rules_report.txt"

    # Get current date and time
    now = datetime.now()
    date_time = now.strftime("%Y-%m-%d %H:%M:%S")

    with open(file_path, "w") as file:
        file.write("=====================================\n")
        file.write(" Firewall Rules Documentation Report\n")
        file.write("=====================================\n\n")

        file.write(f"Date & Time: {date_time}\n\n")

        file.write("-------------------------------------\n")

        for rule in firewall_rules:
            file.write(f"Rule ID     : {rule['id']}\n")
            file.write(f"Protocol    : {rule['protocol']}\n")
            file.write(f"Port        : {rule['port']}\n")
            file.write(f"Action      : {rule['action']}\n")
            file.write(f"Description : {rule['description']}\n")
            file.write("-------------------------------------\n")

        file.write(f"\nTotal Firewall Rules: {len(firewall_rules)}\n")

    print("\nReport saved successfully in 'reports/firewall_rules_report.txt'")