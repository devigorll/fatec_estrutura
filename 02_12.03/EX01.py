lista_original = []

while True: 
    numero = int(input("Digite um número (ou -1 para sair): "))
    
    if numero == -1:
        break
    
    lista_original.append(numero)

def retorna_par(lista):
    lista_par = []
    
    for numero in lista:
        if numero % 2 == 0:
            lista_par.append(numero)
    
    return lista_par

print(f"Lista de números pares: {retorna_par(lista_original)}")