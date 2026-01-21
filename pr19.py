content = "고경명"
def make_element(isopen,tag_name,contet):
    def make_tag(isopen,tag_name):
        angle_bracket =["<",">"]
        slash = "/"
        if isopen ==True :
            open =angle_bracket[0]+tag_name+angle_bracket[1]
            return open
        else :
            close = angle_bracket[0]+slash+tag_name+angle_bracket[1]
            return close
    result =make_tag(isopen,tag_name)+content+make_tag(not isopen,tag_name)
    return result
result_element = make_element(True,"h1",content)
print(result_element)