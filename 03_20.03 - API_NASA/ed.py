# 1. Importando bibliotecas necessárias

import requests                                                                              # Biblioteca para realizar requisições via HTTP
from datetime import datetime, timedelta                                                     # Biblioteca para manipulação de datas

# 2. Variáveis que armazenam a chave de API e a URL base da API do NEO (Near Earth Object) da NASA
API_KEY = "tsJRuk1t8rdRivoPoikJZKv5zAxjIvPhCs8OQKzt"
URL_BASE = "https://api.nasa.gov/neo/rest/v1/feed"

# 2. Entrada de Dados do Usuário
data_inicio = input("Digite a data inicial (YYYY-MM-DD): ")
data_fim = input("Digite a data final (YYYY-MM-DD) ou pressione Enter para +7 dias: ")


# 3. Validando e tratando dos dados de entrada
if not data_fim:
    data_inicio_dt = datetime.strptime(data_inicio, "%Y-%m-%d") # strptime tranforma string em uma varíavel tipo datetime
    data_fim_dt = data_inicio_dt + timedelta(days=7)            # time delta calcula a soma dos dias passados para ele
    data_fim = data_fim_dt.strftime("%Y-%m-%d")                 # strftime transforma a varíavel datetime em string no formato desejado
    print(f"Data final não informada. Usando padrão: {data_fim}")

# 4. Criando arquivo JSON para requisitar os dados da API
parametros = {
    "start_date": data_inicio,
    "end_date": data_fim,
    "api_key": API_KEY
}


# 5 Requisição à API e tratamento da resposta
try:
    response = requests.get(URL_BASE, params=parametros) # Realizando a requisição (GET) para a API informando o arquivo JSON criado com os parâmetros necessários
    response.raise_for_status()                          # Verificando se a resposta foi bem-sucedida (status code 200). Caso contrário, levanta uma exceção.
    data = response.json()                               # Convertendo a resposta JSON em um dicionário Python para facilitar o acesso aos dados
    
    neos = data.get('near_earth_objects', {})            # Acessando os valores contidos na chave "near earth objects" do dicionário ({} contém o valor retornado caso o get não consiga encontrar a chave)
    
    print(f"\n--- Objetos Encontrados entre {data_inicio} e {data_fim} ---")
    
    for date in sorted(neos.keys()): # Cada chave do dicionário "neos" é uma data, e o valor associado a cada chave é uma lista de asteroides que se aproximam da Terra nessa data. O loop percorre cada data (chave) e, para cada data, percorre a lista de asteroides associados a essa data. 
        for asteroid in neos[date]:  # Acessando cada asteroide na lista associada à data atual (date) e extraindo as informações solicitadas para cada asteroide.

            # Extraindo as informações solicitadas
            nome = asteroid['name']

            # Diâmetro máximo em metros
            diametro = asteroid['estimated_diameter']['meters']['estimated_diameter_max']

            # Distância mínima (pegamos a primeira aproximação da lista)
            distancia = asteroid['close_approach_data'][0]['miss_distance']['kilometers']

            # Perigoso (Sim/Não)
            perigoso = "Sim" if asteroid['is_potentially_hazardous_asteroid'] else "Não"
            
            # Corpo que orbita
            orbita = asteroid['close_approach_data'][0]['orbiting_body']
            
            # Exibição organizada
            print(f"\nNome: {nome}")
            print(f" - Diâmetro Máximo: {diametro:.2f} m")
            print(f" - Distância Mínima: {float(distancia):,.2f} km")
            print(f" - Perigoso: {perigoso}")
            print(f" - Orbita: {orbita}")

except Exception as e:
    print(f"Ocorreu um erro: {e}")