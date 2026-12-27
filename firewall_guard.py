ip_address = input("Enter IP Address: ")
port_number = int(input("What Is The Port Number?: "))
protocol = input("Enter TCP Or UDP: ").strip().upper()=="UDP"
encrypted = input("Did You Encrypted?  yes/no: ").lowwer().strip()=="yes"
trusted_ip = input("Trusted Ip yes/no: ").strip().lowwer()=="yes"

threat_score = 0
instant_drop = False

if not trusted_ip and (port_number == 23 or port_number == 445):
    instant_drop = True

if not encrypted and (protocol == "UDP"):
    threat_score = threat_score + 1
if not trusted_ip and (port_number < 1024 or port_number > 49151):
    threat_score = threat_score + 2

if not encrypted and (not trusted_ip):
    threat_score = threat_score + 1

if instant_drop == True:
    print(f'DROP PACKET: {ip_address}')
elif threat_score >= 3:
    print(f"DROP PACKET: {ip_address}")
elif threat_score == 1 or threat_score == 2:
    print(f"FLAG FOR REVIEW: {ip_address}")
else:
    print(f"ALLOW PACKET: {ip_address}")




