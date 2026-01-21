def generate_html_list(items):
    output = "<ul>"

    for item in items :
        output += "<li>"+str(item)+"</li>"
    output += "</ul>"
    return output

my_pokemons = ["피카츄","라이츄"]
my_digimons = ["아구몬","파피몬"]
print(generate_html_list(my_pokemons))
print(generate_html_list(my_digimons))
