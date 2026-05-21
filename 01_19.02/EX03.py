usu = input("Digite uma sequência de números separados por espaços: ")

lista = usu.split()

lista_m4 = [numero for i in lista if len(i) > 4]

    print(lista)
    print(lista_m4)
