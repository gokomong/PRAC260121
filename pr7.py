import socket
import threading #쓰레딩 을 사용하겠음

def handle_client(client_socket, addr): #동작하는 방식만 미리정의해놓음 매개변수로 
    #클라이언트소켓과 ,값을 받음
    print(f"Connected by {addr}")
    #구조를 매서드를 사용해 핸들링하는 방식
    try:#무한반복
    #try는 무한반복이라기보다는 안전장치이다. 프로그램이 끊기지 않기위해  
    # 문제가생겨도 finally로가서 연결을 끊어라 라는 예외처리  
        data = client_socket.recv(1024)
        #클라이언트 요청을 1024byte까지만 받음
        if not data:
            return
        #데이터가없다면 다시 처음으로 돌아가
        request_str = data.decode('utf-8')
        #받은 클라이언트의 요청을 해독해 객체에 할당
        body = "<html><body><h1>Multi-Threaded Server!</h1></body></html>"
        response = f"HTTP/1.1 200 OK\r\nContent-Length: {len(body.encode('utf-8'))}\r\nContent-Type: text/html\r\n\r\n{body}"
        #이건 우리의 응답
        client_socket.sendall(response.encode('utf-8'))
        #이건 보내주는것
    finally:
        client_socket.close()
        #모든 과정이끝나면 클라이언트와의 연결을 끊고 메모리를 확보한다/
HOST = '127.0.0.1'
PORT = 8080

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
#아까 말했던 계속 쓰겠다는 
server_socket.bind((HOST, PORT))
server_socket.listen()
#서버동작
print(f"Multi-Threaded Server Started: http://{HOST}:{PORT}")
#여기부터 진짜시작,반복문사용 
while True:
    client_socket, client_addr = server_socket.accept()
#클라이언트 요청이들어오면 연결할 객체에 할당    #미리 정의해놓을 위의 작업을 실행할 객체를생성 target=동작을설정, 인자로 =클라이언트의 요청을 넣음 
    t = threading.Thread(target=handle_client, args=(client_socket, client_addr))
    t.start()#시작