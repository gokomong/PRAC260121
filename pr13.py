import socket
import urllib.parse

def run_legacy_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(('127.0.0.1', 8080))
    server_socket.listen(5)
    print("Legacy Server running on http://127.0.0.1:8080")

    while True:
        client_socket, addr = server_socket.accept()
        raw_data = client_socket.recv(4096)
        if not raw_data:
            continue

        # --- 이 아래부터가 리팩토링 대상입니다 ---
        
        request_text = raw_data.decode('utf-8')
        
        # 파싱 로직 (함수로 뺄 부분)
        parts = request_text.split("\r\n\r\n", 1)
        header_part = parts[0]
        body_part = parts[1] if len(parts) > 1 else ""
        
        first_line = header_part.split("\r\n")[0]
        method = first_line.split(" ")[0]
        path = first_line.split(" ")[1]

        # 비즈니스 로직 및 응답 생성 (함수로 뺄 부분)
        if method == "GET":
            if path == "/":
                with open("guestbook.txt", "r", encoding="utf-8") as f:
                    content = f.read() # 파일 전체 내용을 문자열로 가져옴
                response_body = response_body = f"""
                <html>
                    <body>
                        <h1>방명록 리스트</h1>
                        <pre>{content}</pre> <hr>
                        <form method="POST" action="/write">
                            <input type="text" name="message">
                            <button type="submit">글쓰기</button>
                        </form>
                    </body>
                </html>
                """
                status = "200 OK"
                
            elif path == "/info":
                response_body ="<h1>"
                status= "200 OK"
            else:
                response_body = "<h1>404 Not Found</h1>"
                status = "404 Not Found"
        
        elif method == "POST":
            if path =="/write":
                if "message=" in body_part:
                    raw_value = body_part.split('messag=')[1]
                    decoded_msg = urllib.parse.unquote(raw_value)
                    
                
                with open("guestbook.txt","a",encoding="utf-8") as f:
                    f.write(body_part+"\n")
                response_body ="<h1>저장성공!</h1><a href='/'>목록돌아가</a>"
                status = "200 OK"

        # 응답 패킷 조립 로직 (함수로 뺄 부분)
        body_bytes = response_body.encode('utf-8')
        header = f"HTTP/1.1 {status}\r\n"
        header += "Content-Type: text/html; charset=utf-8\r\n"
        header += f"Content-Length: {len(body_bytes)}\r\n"
        header += "Connection: close\r\n"
        header += "\r\n"
        
        full_response = header.encode('utf-8') + body_bytes
        
        # --- 여기까지 ---

        client_socket.sendall(full_response)
        client_socket.close()

if __name__ == "__main__":
    run_legacy_server()