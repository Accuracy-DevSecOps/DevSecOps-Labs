DevSecOps Validation & Access Control Scripts

This repository contains two Python practice scripts focused on basic user validation, login attempt tracking, and string manipulation for access control.

Project Files


1. buggy.py (Debugging Exercise)

This script started as a broken code challenge given to me to troubleshoot and fix.
• What it does: It asks for a username and the number of failed login attempts, then decides whether to grant or deny access before logging a quick confirmation message.
• What I fixed:
	• Checked the logic conditions (attempts and len(username)) to make sure the access rules evaluate properly.
	• Fixed the string formatting and syntax errors in the print() statements so the output displays cleanly without crashing.

2. soc_desk.py (Main Assignment)

This was my main assignment, built to simulate a Security Operations Center (SOC) desk check-in tool.
• User Input & Validation: Prompts for an employee's name, username, password, and failed login attempts, converting text inputs into integers where needed for calculations.
• Access & Warning System:
	• Checks if the username is at least 5 characters long and failed attempts are under 5 before granting access.
	• Triggers progressive warnings at 3 and 4 failed attempts, and locks the account if it hits 5 or more.
	• Verifies basic password strength (at least 8 characters and not matching the username).
• Shift/Group Assignment: Uses the modulo operator (% 2 == 0) on the employee number to sort users into either Group A (even numbers) or Group B (odd numbers).
• ID Parsing & Reporting: Takes a sample employee ID (GH-2026-0457), slices out the department code, year, ID number, and last character, masks the username for privacy, and prints a formatted summary report.

How to Run

Make sure you have Python 3 installed, then run either file from your terminal:
bash
python buggy.py
Use code with caution.
bash
python soc_desk.py
Use code with caution.