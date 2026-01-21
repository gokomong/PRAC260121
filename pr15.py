# <h1>고경명</h1>

tag_name = "h1"
angle_bracket =["<",">"]
content = "고경명"

tag_c_open = angle_bracket[0]+tag_name+angle_bracket[1]
tag_c_close = angle_bracket[0]+"/"+tag_name+ angle_bracket[1]
result = tag_c_open+content + tag_c_close
print(result)