name = input("Enter Your Name: ")
job_title = input("Enter Your Job Title: ")
department = input("Enter Your Department: ")
massage = "'Hi My Name Is Accuracy.I Am Very Happy To Work In Your Company '"
print(name,job_title,department,massage)

employee = "Employee name: Jennifer"
identification = "Employee ID: EMP-2026-00125"
depart = "Department: Software Development"
username = "Username: administrator"
attempt = "Number of failed login attempts: 7"
status = "Security status: BLOCKED"
print(employee,identification,depart,username,attempt,status)

user = input("Enter Your Username: ")
con = int( input("Enter The Fail Login Attempt: "))
print(user,con)

length = len(user) 
string = str(con)
print(length,string)
modulo = int(con) % 2

verify = str(status) == "BLOCKED"
guest = str(name) != "Guest"
log = int(con) >= 5
print(verify,guest,log)

The_security_status = False

The_login_attempt = int(con)
The_security_status and The_login_attempt >= 5

The_security_status or The_login_attempt >= 5

The_security_status

if int(con) >= 5:
   print("Account Locked")
elif int(con) >= 3:
    print("Security Warning")
else:

    print("Access Granted")

Alert_id = "SEC-2026-00481"
the_first = str(Alert_id[0])
the_third = str(Alert_id[2])
the_last = str(Alert_id[-1])
the_first_three = str(Alert_id[0:3])
the_year = str(Alert_id[4:8])
the_last_five = str(Alert_id[9:-1])
print(the_first,the_third,the_last,the_first_three,the_year,the_last_five)

admin = "administrator"
first = str(admin[0])
last = str(admin[-1])
second = str(admin[-2])
four = str(admin[:5])
username_last = str(admin[1:-1]) 
entire = str(admin[0:])
print(first,last,second,four,username_last,entire)

Ip = "203.0.113.42"
print(Ip[0:3] ,Ip[9:])

fai = "FAILED_LOGIN"
print(fai[0:7],fai[7:])

username = "administrator"
attempts = int(7)

print(username)
print(attempts >= 7)
print(username[0:5])






