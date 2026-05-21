palavra = input("Informe uma palavra: ")

def palindromo(texto):

    if texto == texto[::-1]:
        print("True")
    else:
        print("False")

palindromo(palavra)