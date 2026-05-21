numero = int(input("Informe um número: "))

def quadrados(n):

    dic = {}

    for i in range(1, n + 1):
        dic[i] = i ** 2

    print(dic)

quadrados(numero)