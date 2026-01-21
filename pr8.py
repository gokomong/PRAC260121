def parse_request(raw_data):
    """
    
    raw_data: 소켓에서 recv로 받은 byte 데이터를 디코딩한 문자열
    반환값: (method, path) 튜플
    """
    # 1. 데이터가 비어있으면 예외 처리
    
    # raw_data = clinet_socket.recv.decode('utf-8')
        
    
    if not raw_data:
        return None, None

    # 2. 줄 단위로 쪼개기 ('\r\n'이 줄바꿈의 표준입니다)
    lines = raw_data.split('\r\n')
    if len(lines)== 0:
        return None,None
    # 3. 제일 첫 번째 줄(Request Line) 가져오기
    # 예: "GET /index.html HTTP/1.1"
    request_line = lines[0]

    # 4. 빈칸(' ')을 기준으로 쪼개서 Method와 Path 추출
    # 힌트: parts = request_line.split(' ')
    # method = parts[0]  -> GET
    # path = parts[1]    -> /index.html
    parts =request_line.split('')
    # (여기서 직접 구현해보세요!)
    method = parts[0]
    path = part[1]
    return method, path

# --- 사용 예시 ---
# request_str = data.decode('utf-8')
# method, path = parse_request(request_str)
# print(f"요청 방식: {method}, 요청 경로: {path}")