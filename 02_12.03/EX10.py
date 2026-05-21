lista = list(map(int, input("Digite números separados por espaço: ").split()))

def segundo_maior(numeros):

    maior = numeros[0]
    segundo = numeros[0]

    for i in range(len(numeros)):
        if numeros[i] > maior:
            segundo = maior
            maior = numeros[i]
        elif numeros[i] > segundo and numeros[i] != maior:
            segundo = numeros[i]

    print(f"O segundo maior número da lista é: {segundo}")

segundo_maior(lista)