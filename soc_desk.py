# It promt the user for a name
employee = input("What Is Your Name ? : ")
# It Promt The User To Enter Username
username = input("Enter Your Username: ")
# It Promt The User For Password To Be Entered
password = input("Enter Password: ")
# This Is a promt for  Failed Login Attempts 
failed_attempts = input("Enter Your Fail Login Attempt: ")
# Here Is To Convert The Login Attempts In Number For Python To identify 
convert = int(failed_attempts)
both = len(username) >= 5 and convert < 5
if both:
    print("Access Granted")
else:
    print("Access Denied ")
if convert == 3:
   print("WARNING:One Try Left")
elif convert == 4:
    print("WARNING:One More Try And Your Account Will Be Locked")
else:
    print("ACCOUNT IS LOCKED")
check = len(password) >= 8 and username != password
employee_number = int(input("Enter The Employee Number: ")) % 2 == 0
if employee_number:
    print('Group A')
else:
    print("Group B")

print(employee, username, failed_attempts, convert, both, check)
employee_id = "GH-2026-0457"
department_code = employee_id[:2]
year = employee_id.split("-")[1]
number = employee_id[8:12]
last = employee_id[-1]
masked_username = username[:2] + "***"
print(f"Report => | Department Code:{department_code} | Year:{year} | Number:{number} | Last Character:{last} | Username:{masked_username}")
