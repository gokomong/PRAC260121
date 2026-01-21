# 예제 1: 리스트 아이템 (Menu Item)
# 웹사이트의 내비게이션 메뉴나 할 일 목록(To-do)은 보통 <li> 태그로 이루어집니다.

# 구조: <li>내용</li>

# 미션: 3개의 메뉴 이름(Home, About, Contact)이 담긴 리스트를 만들고, 반복문(for)을 사용해서 3개의 <li> 태그를 생성해 보세요.

# 포인트: 리스트 데이터를 어떻게 HTML 문자열로 한 번에 합칠 것인가?
menu =["home","about","contact"]
momo = ""
for m in menu :
    def make_element(tag_name,menu):
        def make_tag(tag,is_close=False):
            if is_close:
                return f"</{tag}>"
            return f"<{tag}>"
        return f"{make_tag(tag_name)}{m}{make_tag(tag_name,is_close=True)}"

    result_element = make_element("li",menu)
    momo += result_element

print(momo)