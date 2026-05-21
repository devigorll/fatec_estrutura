usu = input("Digite uma sequência de números separados por espaços: ")

lista = usu.split()
lista_int = [int(i) for i in lista]

lista_quadrados = []

for i in range(len(lista_int)):
    lista_quadrados.append(lista_int[i] ** 2)

print(lista)
print(lista_quadrados)