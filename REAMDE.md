# A client and server communication in python 
This code is written in python to demonstrate how a communication between a client  and server could easily be written few lines of codes. 

The concept is for the client to connect to server program remotely and sending information to the server. The client will send to the server a file name to be searched by the server program.The work of the server is to search for the file in all its directories recursively.  If the file is found, the file url will be sent to the client. 

## Important files in the program

1 - client.py  : The program that connect to the server. 
2 - server.py  : The server program that continually listening to incomming connection from client.
3 - utilities.py : Hosts few utitlites functions that help in searching and retrieving file over the network.

## How to run the program

To run the server program, you must type: python server.py
To run the client program, you must type: python client.py

In the client terminal, type the file name to search. Or type stop to end the connection.


[Visit the video for a tutorial](https://youtu.be/9qGT8vbKsdE)


