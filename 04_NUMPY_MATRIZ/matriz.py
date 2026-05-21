import numpy as np
import random as rd


# Criando uma matriz 5x5 composta por números 0 
matriz = np.zeros((5,5), dtype = int)

# Percorrendo a matriz e a preenchendo usando a biblioteca random.
for i in range(5):
    for j in range(5):
        matriz[i][j] = rd.randint(1,100)

# Salvando a matriz num arquivo TXT 
np.savetxt("matriz.txt", matriz, delimiter=",", fmt="%d")

# Recuperando a matriz do arquivo TXT
matriz_recuperada = np.loadtxt("matriz.txt", dtype=int, delimiter=",")

# Recuperando os valores 3x3 da matriz original, [1:4, 1:4] representa da linha 2-3 e coluna 2-3
matriz_33 = matriz_recuperada[1:4, 1:4]

# Transformando a matriz 3x3 em uma lista ordenada
lista_33 = np.sort(matriz_33.flatten())

# Voltando a lista ordenada para uma matriz 3x3, a função reshape serve para indicarmos quais as dimensões a matriz trera
lista_para_salvar = np.array(lista_33).reshape(3,3)

# Realocando a submatriz ne lgar solicitado da matriz original
matriz_recuperada[1:4, 1:4] = lista_para_salvar

# Salvando a matriz modificada no arquivo txt
np.savetxt("matriz.txt", matriz_recuperada, delimiter=",", fmt="%d")


# Cálculos

# Calculando os valores para a matriz 5x5
mediaA = np.mean(matriz_recuperada)
medianaA = np.median(matriz_recuperada)
maximoA = np.max(matriz_recuperada)
minimoA = np.min(matriz_recuperada)

# Calculando os valores para a matriz 3x3
mediaB = np.mean(matriz_33)
medianaB = np.median(matriz_33)
maximoB = np.max(matriz_33)
minimoB = np.min(matriz_33)

# Criando o arquivo TXT para exibir os resultados

with open("calculos.txt", "w", encoding="utf-8") as f:

    f.write("Matriz 5x5:\n")
    f.write("\n")
    f.write(f"Média: {mediaA:.2f}\n")
    f.write(f"Mediana: {medianaA:.2f}\n")
    f.write(f"Máximo: {maximoA:.2f}\n")
    f.write(f"Mínimo: {minimoA:.2f}\n")

    f.write("\n")
    f.write("-----------------------------\n")
    f.write("\n")

    f.write("Matriz 3x3:\n")
    f.write("\n")
    f.write(f"Média: {mediaB:.2f}\n")
    f.write(f"Mediana: {medianaB:.2f}\n")
    f.write(f"Máximo: {maximoB:.2f}\n")
    f.write(f"Mínimo: {minimoB:.2f}\n")

# Criando a matriz transporta da matriz 5x5
matriz_transposta = matriz_recuperada.T

# Salvando a matriz transposta no arquivo TXT
np.savetxt("matriz_transposta.txt", matriz_transposta, delimiter=",", fmt="%d")












