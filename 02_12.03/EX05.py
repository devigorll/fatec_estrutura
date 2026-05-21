numero = int(input("Informe um número: "))

def retorna_primos(n):

    primos = []

    for num in range(2, n + 1):
        primo = True

        for i in range(2, num):
            if num % i == 0:
                primo = False

        if primo:
            primos.append(num)

    print(f"Os números primos de 1 até {n} são: {primos}")

retorna_primos(numero)