# [과제] 주석의 설명대로 함수를 완성해 보세요.

def parse_request(raw_data):
    """
    소켓에서 받은 바이트 데이터를 해석하여 
    딕셔너리 {'method': '...', 'path': '...', 'body': '...'}로 반환합니다.
    """
    if not raw_data :
        return None,None,None
    request_text = raw_data.decode('utf-8')
    
    # 1. 헤더와 바디를 분리하세요 (\r\n\r\n 기준)
    # 여기에 코드를 작성하세요
    line = request_text.split("\r\n")
    header = line[1]
    body_conetent = line[2]
    # 2. 첫 번째 줄(Request Line)에서 method와 path를 추출하세요
    # 여기에 코드를 작성하세요
    hh =header.split(" ")
    method = hh[0]
    path =hh [1]
    # 3. 딕셔너리에 담아 반환하세요
    return {
        'method': method,
        'path': path,
        'body': body_content
    }

# ---------------------------------------------------------
# 위 함수를 만들었다면, 이제 while문 안에서는 이렇게 쓸 수 있습니다:
# data = client_socket.recv(4096)
# request_info = parse_request(data)
# if request_info['method'] == 'GET': ...