import socket
import threading

HEADER = 64  # Demands that the first message from a client is 64 bytes
SERVER = socket.gethostbyname(socket.gethostname())
PORT = 5050
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "disconnect"


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER, PORT))

CONNECTED = True

def handle_message():
    while CONNECTED:
        incoming_message = client.recv(2048).decode(FORMAT)
        print(incoming_message)

def send(msg):
    message = msg.encode(FORMAT) # Encodes message from string to bytes
    msg_length = len(message)

    # Find and pad length of message we want to send
    send_length = str(msg_length).encode(FORMAT)  
    send_length += b' '*(HEADER - len(send_length))
    client.send(send_length)
    client.send(message)
    #print(client.recv(2048).decode(FORMAT))  # Receives any messages back from the client


while CONNECTED:
    thread = threading.Thread(target=handle_message)
    thread.start()
    message = input()
    if message != DISCONNECT_MESSAGE:
        send_thread = threading.Thread(target=send, args=(message, ))
        send_thread.start()
    else:
        send_thread = threading.Thread(target=send, args=(message, ))
        send_thread.start()
        CONNECTED = False




    
