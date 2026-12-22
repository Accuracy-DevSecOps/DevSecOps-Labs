role = input("Role: ")
hour = int(input("Hour: "))
if hour < 6 or hour >= 22:
    print("Suspicious login")
print("Role is " + role + 5)