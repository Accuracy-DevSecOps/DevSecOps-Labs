username = input("Username: ")
attempts = int(input("Failed attempts: "))
if attempts >= 5 and len(username) >= 5:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")
print(f"|User:{username} checked|")