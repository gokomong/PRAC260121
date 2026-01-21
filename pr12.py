# import socket
# import threading

# def




# HOST = '127.0.0.1'
# PORT = 8080
# server_socket =socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR ,1)
# server_socket.bind((HOST,PORT))
# server_socket.lsien()

# while True :
#     client_socket, client_addr = server_socket.accept()
    
#     t = threading.Thread(target=handle_client, args=(client_socket, client_addr))
#     t.start()
