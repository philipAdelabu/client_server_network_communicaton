import socket  # importing the socket that will be responsible for the communication
import os
from utilities import findfiles 



def server():
    # creating a socket that make use of ip4 address family, and a TCP stream for communication
    socket_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    host = socket.gethostname()
    port = 5643
    socket_server.bind((host, port)) # binding the socket to a port and host.

    socket_server.listen(4)
    try:
        while True:
            print(f"Server listening on {host}:{port}")
            conn, addr = socket_server.accept()
            print(f" [+] new connection accepted from {addr}")
    
            while True:
                data = conn.recv(1024).decode('utf-8')
                if data in ['stop', 'exit', 'end', 'finish', 'close']:
                    print(f"[-] connection closed with host {addr}")
                    break
                print(f"Data received from the client : {data}")
                msg = f"Searching..."
                conn.sendall(msg.encode())
                files = findfiles(data)
                if files and len(files) > 0:
                    print("Found related files")
                    conn.sendall("Found related files..".encode())
                    for file in files:
                        conn.sendall(file.encode())
                        print(file)
                else:  
                    conn.sendall("File not found".encode())

                conn.sendall("finish".encode())
                print(f"Waiting to receive from {addr}")

    except KeyboardInterrupt:
        print("\n Server shuttingdown.. ")
    finally:
        conn.close()
    print("The end of server !!")

if __name__ == '__main__':
    server()