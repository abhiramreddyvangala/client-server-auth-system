import socket
from datetime import datetime

server = socket.socket()
server.bind(('localhost', 9999))
server.listen()

print("Server started... Waiting for connection...")
 
users = {
    "admin": "1234",
    "user1": "pass"
}

client, addr = server.accept()
print(f"Connected to {addr}")

client.send("Enter username: ".encode())
username = client.recv(1024).decode()

client.send("Enter password: ".encode())
password = client.recv(1024).decode()

if username in users and users[username] == password:
    client.send("Login Successful\n".encode())
    print(f"{username} logged in")

   
    while True:
        client.send("Enter command: ".encode()).lower()
        command = client.recv(1024).decode()

        if command == "time":
            current_time = datetime.now().strftime("%H:%M:%S")
            client.send(f"Server Time: {current_time}\n".encode())

        elif command.startswith("msg"):
            message = command[4:]
            print(f"Message from {username}: {message}")
            client.send("Message received\n".encode())

        elif command == "exit":
            client.send("Goodbye\n".encode())
            print(f"{username} disconnected")
            break

        else:
            client.send("Invalid Command\n".encode())

else:
    client.send("Invalid Credentials\n".encode())
    print("Login failed")

client.close()
server.close()