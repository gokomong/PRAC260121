tag_name ="h1"
content ="고경명"

def make_tag(isopen):
    angle_bracket=["<",">"]
    slash = "/"

    if isopen ==True:
        open = angle_bracket[0]+tag_name+angle_bracket[1]
        return open
    else :
        close =angle_bracket[0]+slash+tag_name+angle_bracket[1]
        return close
    
result = make_tag(True)+content+make_tag(False)
print(result)
#전역변수 하나가 지역으로 들어와 안전해졌구나?>