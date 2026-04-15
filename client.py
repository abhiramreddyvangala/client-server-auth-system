import socket

client = socket.socket()
client.connect(('localhost', 9999))

print(client.recv(1024).decode(), end="")
username = input()
client.send(username.encode())

print(client.recv(1024).decode(), end="")
password = input()
client.send(password.encode())

response = client.recv(1024).decode()
print(response)

if "Successful" in response:

    while True:
        print(client.recv(1024).decode(), end="")
        command = input()
        client.send(command.encode())

        response = client.recv(1024).decode()
        print(response)

        if command == "EXIT":
            break

client.close()