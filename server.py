import socket  # importing the socket that will be responsible for the communication
import os
from utilities import getfilename 

def findfiles(filename, path=None):
    if path is not None:
        network_path = r""+path
    else:
        network_path = r"\\ALGORITHM\Users\user\Documents\Doc"
    extension = ''
    for i in range(len(filename) - 1, 0, -1):
        extension += filename[i]
        if filename[i] == '.':
            break
    extension = extension[::-1]
    found = []
    #search for files with specific extension
    for root, dirs, files in os.walk(network_path):
        for file in files:
            print((os.path.join(root, file)))     
            name = getfilename((os.path.join(root, file)))
            if name.lower() == filename.lower() and file.endswith(extension):
                found.append(os.path.join(root, file))
    if found:
        return found 
    return False



def server():
    # creating a socket that make use of ip4 address family, and a TCP stream for communication
    socket_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    host = socket.gethostname()
    port = 5643
    socket_server.bind((host, port)) # binding the socket to a port and host.

    socket_server.listen(4)
    print(f"Server listening on {host}:{port}")

    try:
        while True:
            conn, addr = socket_server.accept()
            print(f" [+] new connection accepted from {addr}")
    
            while True:
                data = conn.recv(1024).decode('utf-8')
                if data in ['stop', 'exit', 'end', 'finish', 'close']:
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