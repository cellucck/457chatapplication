# 457chatapplication

To run this, you just need a computer with at least 3 terminals open. Do the following:
- Run python3 socket_server.py: This will get the server running and listening for connections
- Run python3 socket_client.py: Do this is as many separate terminal windows as you'd like.
  -   You can add connections, send messages as you'd like and all messages sent by any connection will be broadcast
  -   to the rest of the clients.
 
- To end any individual connection, just type "disconnect" in the terminal prompt space

- **Note:** Currently the python files have one IP address hard coded into the code, but you can change this to your IP address or use socket.gethostbyname(socket.gethostname()) to have it apply to your machine.
