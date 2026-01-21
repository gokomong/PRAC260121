def create_li_tag(content):
    return f"<li>{content}</li>"
def create_ul_component(data_list):
    if not data_list:
        return
    list_items =[]
    for data in data_list:
        tag= create_li_tag(data)
        list_items.append(tag)
    body="\n".join(list_items)
    return f"<ul>\n{body}\n</ul>"
pokes =["피카츄","라이츄","파이리"]
final_html = create_ul_component(pokes)
print(final_html)