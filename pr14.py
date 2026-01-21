from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

class MyHandler(BaseHTTPRequestHandler):
    
    # GET 요청 처리
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            # 파일 읽기
            try:
                with open("guestbook.txt", "r", encoding="utf-8") as f:
                    content = f.read()
            except FileNotFoundError:
                content = "글이 없습니다."

            response = f"<h1>방명록</h1><pre>{content}</pre><a href='/info'>쓰러가기</a>"
            self.wfile.write(response.encode('utf-8'))

        elif self.path == "/info":
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            form = """
            <form method="POST" action="/write">
                <input type="text" name="msg">
                <button>전송</button>
            </form>
            """
            self.wfile.write(form.encode('utf-8'))

    # POST 요청 처리
    def do_POST(self):
        if self.path == "/write":
            # 데이터 길이 확인 및 읽기 (라이브러리가 제공하는 기능)
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            
            # 데이터 정제 (우리가 고민했던 부분)
            msg = urllib.parse.unquote(post_data.split("msg=")[1]).replace('+', ' ')
            
            # 저장
            with open("guestbook.txt", "a", encoding="utf-8") as f:
                f.write(msg + "\n")
            
            # 리다이렉트 응답 (303 코드를 쓰면 브라우저가 자동으로 이동함)
            self.send_response(303)
            self.send_header('Location', '/')
            self.end_headers()

# 서버 구동
if __name__ == "__main__":
    server = HTTPServer(('127.0.0.1', 8080), MyHandler)
    print("http.server 실행 중: http://127.0.0.1:8080")
    server.serve_forever()