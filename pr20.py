content = "고경명"

def make_element(tag_name,content):
    def make_tag(tag,is_close=False):
        if is_close:
            return f"</{tag}>"
        return f"<{tag}>"
    return f"{make_tag(tag_name)}{content}{make_tag(tag_name,is_close=True)}"

result_element = make_element("h1",content)
print(result_element)