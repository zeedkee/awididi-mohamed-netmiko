from netmiko import ConnectHandler

def acces_netmiko():
 cisco = {
  "device_type":"cisco 8000v",
  "host": "sandbox-iosxe-latest-1.cisco.com",
  "username" : "admin",
  "password" : "C1sco12345",
  "port" : "22"
}

net_connect = Connect_Handler(**cisco)
print(net_connect.send_command("show clock"))

interfaces=net_connect.send_command("show interfaces")

with open("interfaces.txt","w") as f:
 f.write(interfaces)

net_connect.disconnect()

def dire_salut():
    print("Salut, Git!")

dire_salut()

print("Hello,Git!")

