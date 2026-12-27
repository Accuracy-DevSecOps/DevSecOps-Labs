username = input("Enter Your Username: ")
failed_attempt = int(input("Enter Failed Attempts: "))
country = input("Enter Country: ").lower().strip()
vpn = input("Are You Using VPN ? (YES/NO)").upper().strip()

alert = 0
if failed_attempt > 3:
    alert = alert + 1
if country != "ghana":
    alert = alert + 1
if vpn == "YES":
    alert = alert + 1
if alert >= 2:
    print("BLOCK ACCOUNT")
elif alert == 1:
    print("SEND WARNING")
else:
    print("ALLOW LOGIN")
