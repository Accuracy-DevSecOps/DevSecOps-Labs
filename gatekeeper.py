username = input("Enter Your Username: ")
#I am trying something so don't complain okay, I just want you to see how brilliant I am I just want to involve my thinking capability if that's okey 
password = len(input("Enter Your Password Mr "+username+":"))
role = input("Welcome Mr " +username+" Enter Your Role Sir: ")
#reality I know no one will ask anybody to write a fail attempt especially if that person is trying to break in or something.so I will just think of it as theoretically 
failed_attempt = int(input("Enter Your Failed Attempts: "))
hour = int(input("Enter The Login Hour: "))

if password >= 10:
    strength = "STRONG PASSWORD"
elif password == 8 or password == 9:
    strength = "MEDIUM PASSWORD"
else:
    strength = "WEAK PASSWORD"
print(strength)

if hour < 6 or hour >= 22:
    suspicious = True
else:
    suspicious = False

print(suspicious)

if failed_attempt >= 5:
    locked = True
else:
    locked = False
print(locked)

if locked == False and not strength == "WEAK PASSWORD" and not (role == "admin" and strength == "MEDIUM PASSWORD"):
    grant_access = True
else:
    grant_access = False

if grant_access == True:
    print("Access Granted Welcome Back Mr "+username+" ")
else:
    print("!!!Access Denied")

