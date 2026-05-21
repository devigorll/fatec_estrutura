lista = []

for i in range(1,3):
    numero = int(input(f"Informe o {i}º número: "))
    lista.append(numero)

def retorna_max(param):
    return max(param)

print(f"O maior número da lista é: {retorna_max(lista)}")