role = input("Role: ")
hour = int(input("Hour: "))
if hour < 6 or hour >= 22:
    Suspicious = True
else:
    Suspicious = False
print(f"Role is {role}")