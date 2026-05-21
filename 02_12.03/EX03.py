palavra = input("Informe uma palavra:")

def retorna_vogais(nome):

    x = 0

    for i in range(len(nome)):
        if nome[i] in "aeiouAEIOU":
            x += 1
    print(f"A palavra '{nome}' tem {x} vogais.")

retorna_vogais(palavra)