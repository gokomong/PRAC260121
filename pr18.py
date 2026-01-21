content ="고경명"

def make_tag(isopen,tag_name):
    angle_bracket = ["<",">"]
    slash = "/"
    if isopen ==True :
        open= angle_bracket[0]+tag_name+angle_bracket[1]
        return open
    else :
        close =angle_bracket[0]+slash+tag_name+angle_bracket[1]
        return close
for _ in range(100):
    result = make_tag(True,"h1")+content+make_tag(False,"h1")
    print(result)