import socket 
from urllib.request import urlretrieve
from  utilities import getextension, getfilename 
import os 


def client():

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    host = socket.gethostname()
    port = 5643
    client.connect((host, port))
    print("Client >> ")
    print("Client now connected.. ")

    print("Enter the filename to search : ")
    message = input(" -> ")
    fileurl = ''
    while message.lower().strip() not in ['stop', 'exit', 'end', 'close, finish']:
        client.sendall(message.encode())
        while True:
          data = client.recv(1024).decode('utf-8')
          if not data:
             print("Nothing received..")
             break
          print(f'From server >> {data}')
          if data != 'File not found' and data != "Searching..." and data != 'finish':
             fileurl = data
          if data == 'finish':
             break
        
        print("Enter the filename to search : ")
        message = input(" -> ")
    client.sendall("stop".encode())
    client.close()

    # Now is the time to retrieve the file.
    if fileurl != "" and len(fileurl) > 2: 
       ans = input("Do you want to retrieve the file [Yes|No]? ")
       if ans.lower()[0] == 'y':
          print("the file url : "+fileurl)
          fileurl = 'file:'+fileurl
          filename = getfilename(fileurl)
          extension = getextension(fileurl)
          print(f"file path: {fileurl}")
          print(f"File name {filename}")
          print("extension: "+ extension)
          urlretrieve(fileurl, "cache_files\\"+filename)
          print(f"{filename} successfully saved.")

       
    print('The end of client !!')


client()