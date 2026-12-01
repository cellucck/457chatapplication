import socket
import threading

HEADER = 64  # Demands that the first message from a client is 64 bytes
PORT = 5050
SERVER = socket.gethostbyname(socket.gethostname())
FORMAT = 'utf-8'
DISCONNECT_MESSAGE = "disconnect"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((SERVER, PORT))



MESSAGES = []
CLIENTS = {}



def broadcast_message(addr, msg):
    addresses = CLIENTS.keys()
    for address in addresses:
        if address != addr:
            connection = CLIENTS[address]
            connection.send((f"[FROM {addr}]: {msg}").encode(FORMAT))



def handle_client(conn, addr):
    '''
    Runs in indiviudal threads, one for each client
    '''
    print(f"[NEW CONNECTION] {addr} connected.")
    connected = True
    while connected:
        # Receives message signifying the incoming message length
        msg_length = conn.recv(HEADER).decode(FORMAT)
        #broadcast_thread = threading.Thread(target=broadcast_message)
        #broadcast_thread.start()
        # If msg_length is not None --> only want real messages interpreted
        if msg_length:
            msg_length = int(msg_length)  # Length of incoming message (bytes)
            msg = conn.recv(msg_length).decode(FORMAT)
            if msg != DISCONNECT_MESSAGE:
                broadcast_message(addr, msg)
                print(f"[{addr}] {msg}")
            #conn.send((f"[ECHO] {msg} was received").encode(FORMAT))
            if msg == DISCONNECT_MESSAGE:
                connected = False         # Ends the connection loop
                del CLIENTS[addr]


    # Formally Closes the connection
    conn.close()

def start():
    '''
    Handle new connections and distribute to communication handler
    '''
    server.listen()
    print(f"[LISTENING] Server is listening on {SERVER}")
    while True:
        conn, addr = server.accept()  # Code waits on this line until it gets a new connection

        # Pass new connection as a thread to handle_client()
        CLIENTS[addr] = conn
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")


print("[Starting] server is starting...")
start()

