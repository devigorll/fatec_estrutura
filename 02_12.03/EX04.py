lista = input("Informe palavras separadas por espaço: ").split()

def concatena(lista_strings):

    texto = ""

    for i in range(len(lista_strings)):
        texto += lista_strings[i]

        if i < len(lista_strings) - 1:
            texto += ", "

    print(f"Resultado: {texto}")

concatena(lista)

