import socket
client_socket, client_addr = server_socket.accept()
    
    # 손님 오면 알바생(Thread) 생성 및 투입
    t = threading.Thread(target=handle_client, args=(client_socket, client_addr))
    t.start()

# ---------------------------------------------------------
# [1] 도구함 (Helper Function)
# 설명: 복잡한 문자열을 정리해주는 '요리 재료 손질' 담당입니다.
# ---------------------------------------------------------
def parse_request(raw_data):#raw_data를 매개변수로 사용해서 실행하는 매서드인거고
    if not raw_data:
        return None, None
    #이거는 데이터가 없을떄의 예외처리인거고
    # "GET /index.html HTTP/1.1" -> 줄 단위 분리
    lines = raw_data.split('\r\n') #이건 HTTP 요청의 세부분을 줄단위로 끊어서 해석하곘다 나눈거고
    if len(lines) == 0:# 이것도 예외처리
        return None, None

    # 첫 줄만 가져와서 칸 띄우기로 쪼갬
    request_line = lines[0]  # 예: "GET /home HTTP/1.1"
    parts = request_line.split(' ')
    #첫줄을 가져와서 /별로 짤라서 3부분을 parts 에 할당한거고?
    if len(parts) < 2:
        return None, None
    #이것도 하나만있어야하는데 있어야하는데 응답의 다른부분이있으면 예외처리를 해주는거고
    method = parts[0]  # "GET" 
    path = parts[1]    # "/home"
    #이건 우리가 분석한 첫줄에 요청과 경로를 GET요청을 method에담고 path경로를 path에담고
    #이값을 반환해 사용하겠다 하는거구나
    return method, path


# ---------------------------------------------------------
# [2] 알바생 행동강령 (Thread Function)
# 설명: 손님 한 명을 맡았을 때 처음부터 끝까지 처리하는 로직입니다.
# ---------------------------------------------------------
def handle_client(client_socket, addr):
    print(f"[+] 새 손님 입장: {addr}")
    
    try:
        # 1. 듣기 (Receive)
        byte_data = client_socket.recv(1024)
        if not byte_data:
            return # 말 없으면 퇴근
            
        raw_data = byte_data.decode('utf-8')

        # -----------------------------------------------------
        # 🚩 2. 해석하기 (Parsing) - 여기가 아까 만든 그곳입니다!
        # -----------------------------------------------------
        method, path = parse_request(raw_data)
        print(f"   ㄴ 분석 결과: [{method}] 방식으로 [{path}]를 원함")
        #모듈화를 시켜서 기능을 분리를 하고 분리해 정의 해놓은 기능을 가져와
        #여기서 경로를 설정해주는거구나
        # 3. 처분하기 (Routing) - 여기가 바로 do_GET 의 역할입니다!
        if method == 'GET':
            if path == '/':
                response_body = "<h1>Welcome to Main Page</h1>"
            elif path == '/ai':
                response_body = "<h1>AI Learning Center</h1>"
            else:
                response_body = "<h1>404 Not Found...</h1>"
        else:
            response_body = "<h1>Only GET is supported</h1>"

        # 4. 포장해서 보내기 (Response)
        response_header = f"HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n"
        full_response = response_header + response_body
        
        client_socket.sendall(full_response.encode('utf-8'))

    except Exception as e:
        print(f"에러 발생: {e}")
    finally:
        client_socket.close()
        print(f"[-] 손님 퇴장: {addr}")


# ---------------------------------------------------------
# [3] 본사 (Main Server)
# 설명: 문만 열어두고 알바생만 계속 뽑는 역할입니다.
# ---------------------------------------------------------
HOST = '127.0.0.1'
PORT = 8080

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"🚀 서버가 시작되었습니다. http://{HOST}:{PORT} 접속 대기중...")

while True:
    client_socket, client_addr = server_socket.accept()
    
    # 손님 오면 알바생(Thread) 생성 및 투입
    t = threading.Thread(target=handle_client, args=(client_socket, client_addr))
    t.start()