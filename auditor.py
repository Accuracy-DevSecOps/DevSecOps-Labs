server = input("Enter The Server Name: ")
port = int(input("Enter Port Number: "))
password_length = int(input("Enter Password Length: "))
tls = input("Is TLS enabled? (yes/no): ").lower().strip()
hour = int(input("Enter hour (0-23): "))

risk = 0

if password_length < 8:
    risk += 1

if tls == "no":
    risk += 1

if port == 22 or port == 3389:
    risk += 1

if hour < 6 or hour >= 22:
    risk += 1

if risk >= 3:
    print("HIGH")
elif risk == 2:
    print("MEDIUM")
else:
    print("LOW")
    