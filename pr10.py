#함수 만들기 매번 헤더 적고, 바이트 계산하고, \r\n 붙이는 게 귀찮으니까, 글자만 넣으면 완벽한 HTTP 응답 바이트를 반환하는 함수를 만들어보는 겁니다.
def make_http_response(body_text) :
    response =f"HTTP/1.1/x\r\n\r\n{response_header}\r\n\r\n{body_text}" 
    response.decode("utf-8")
    return