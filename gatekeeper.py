# Get user details and convert attempts/hour to integers so we can compare numbers later
username = input("Enter Your Username: ")
password_length = len(input("Enter Your Password Mr " + username + ": "))
role = input("Welcome Mr " + username + " Enter Your Role Sir: ").lower().strip()
failed_attempt = int(input("Enter Your Failed Attempts: "))
hour = int(input("Enter The Login Hour: "))

# Check password length to figure out how strong it is and save it for the final check
if password_length >= 10:
    strength = "strong"
elif password_length == 8 or password_length == 9:
    strength = "medium"
else:
    strength = "weak"

# Flag odd login hours (before 6am or from 10pm onwards) as suspicious activity
if hour < 6 or hour >= 22:
    suspicious = True
else:
    suspicious = False

# Lock the account if there are too many failed tries to prevent brute-force attacks
if failed_attempt >= 5:
    locked = True
else:
    locked = False

# Make the final access decision: block locked accounts, weak passwords, and admins with medium passwords
if not locked and not strength == "weak" and not (role == "admin" and strength == "medium"):
    grant_access = True
else:
    grant_access = False

if grant_access:
    print("Access Granted Welcome Back Mr " + username + " ")
else:
    print("!!!Access Denied")

# Pull specific details out of the fixed server code format for the audit log
code = "SRV-ACC-2026-014"
code_type = code[4:7]
year = code[8:12]
id_number = code[-3:]
print(f"|The Full Code: {code} |Type:{code_type}| Year:{year}|Id Number: {id_number}|")

# Use the remainder operator to split tickets evenly between Team A and Team B
ticket = int(input("Enter Your Ticket Number: "))

if ticket % 2 == 0:
    team = "Team A"
else:
    team = "Team B"
print(f"Assigned to: {team}")
