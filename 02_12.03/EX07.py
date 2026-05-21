lista = list(map(int, input("Digite números separados por espaço: ").split()))
x = int(input("Informe o número que deseja contar: "))

def contar(lista, valor):

    contador = 0

    for i in range(len(lista)):
        if lista[i] == valor:
            contador += 1

    print(f"O número {valor} aparece {contador} vezes.")

contar(lista, x)