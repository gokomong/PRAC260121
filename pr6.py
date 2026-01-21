import socket #소켓 라이브러리를 가져오겠다

HOST = '127.0.0.1' #bind하기전에 미리 ip와 사용할 port를 설정해놓겠다
PORT = 8080

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)# ipv4방식을 사용하고 ,연결이끊기지않는 SCCK_STREAM방식을 사용하겠다.
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# 단일쓰레딩 방식의 소켓을 사용하겠다.
server_socket.bind((HOST, PORT))#bind해주는 위에 할당했던 ip와 포트를 사용하겠다
server_socket.listen()#대기열 선언

print(f"Server start: http://{HOST}:{PORT}")#시작되는지 로그를 통해 확인할수있음

while True: #계속 반복하겠다 선언
    client_socket, client_addr = server_socket.accept()
    #클라이언트와 통신할 객체를 선언해주고 accept()를통해 들어온값을 
    #client_socket과 ,client_addr에 담겠다
    data = client_socket.recv(1024)
    #recv()받을 데이터의 양을 정해놓음 1024byte까지 받겠다
    if not data:
        client_socket.close()
        continue
    #데이터가 없다면 클라이언트와의 연결을 종료하고 계속 진행한다.    
    request_str = data.decode('utf-8')#응답받은 클라이언트 요청을 byte에서 스트링으로 바꿔주고 utf-8유니코드방식을 통해 하겠다.
    # print(request_str)
    
    body = "<html><body><h1>My First Raw Socket Server</h1></body></html>"
    , bdoy객체에 html문자열을 담아 보내줄것을 설정
    response = f"HTTP/1.1 200 OK\r\nContent-Length: {len(body.encode('utf-8'))}\r\nContent-Type: text/html\r\n\r\n{body}"
    #http 응답 규칙을 적용한 f스트링을 사용한 스타트라인, 이스케이프를통한 통제해서 객체에 응닶값을 한줄의 코드로 할당 
    client_socket.sendall(response.encode('utf-8'))
    #클라이언트에게 응답을 해주는 send 보다좋은sendall을 사용해 http응답값을 클라이언트에게 byte로 만들어 전송
    client_socket.close()
    #연결이끝났으니 클라이언트와의 연결을 끊는다