usu = input("Digite uma sequência de números separados por espaços: ")

lista = usu.split()


lista_set = set(lista)

print(lista)
print(f"Números únicos: {lista_set}")
print(f"Quantidade: {len(lista_set)}")
print(f"Em ordem: {sorted(lista_set)}")