usu = input("Digite uma sequência de números separados por espaços: ")

lista = usu.split()
lista_int = [int(i) for i in lista]

lista_par = []

for i in range(len(lista_int)):

    if i % 2 == 0:
        lista_par.append(lista_int[i])

media = sum(lista_int) / len(lista_int)

segundo_cima = sorted(lista_int, reverse=True)


print(lista)
print(lista_par)
print(lista[1:-1])
print(f"A média dos números é: {media}")
print(segundo_cima[1:])
