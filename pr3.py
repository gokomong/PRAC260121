def make_pokemon_html():
    data =["피카츄","라이츄","파이리"]
    result = "<ul>"
    for item in data:
        result += "<li>"+item +"</li>"

    result += "</ul>"
    return result
print(make_pokemon_html())