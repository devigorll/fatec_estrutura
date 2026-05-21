pessoas = {
    "Ana": 25,
    "Carlos": 40,
    "Maria": 32
}

def mais_velho(dic):

    maior_idade = 0
    nome = ""

    for pessoa in dic:
        if dic[pessoa] > maior_idade:
            maior_idade = dic[pessoa]
            nome = pessoa

    print(f"A pessoa mais velha é {nome} com {maior_idade} anos.")

mais_velho(pessoas)