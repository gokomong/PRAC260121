pokemons =["피카츄","라이츄","파이리","꼬부기"]
def create_list():
    html_out = "<u1>"
    for name in pokemons :
        html_out = html_out + "<li>"+ name +"</li>"
    html_out = html_out+"</ul>"
    return html_out
print(create_list())
