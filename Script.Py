import requests
import pandas as pd

# Aqui deve ser colocado a chave real da API que deve ser pega no site (url)
API_KEY = "Colocar Chave Aqui" 
URL = "https://pokemontcg.io"

# Exemplo de Filtro: buscando cartas que tenham "Pikachu" no nome
headers = {"X-Api-Key": API_KEY}
params = {"q": "name:pikachu", "pageSize": 20} # Limitado a 20 

print("Buscando dados na API...")
response = requests.get(URL, headers=headers, params=params)

if response.status_code == 200:
    dados = response.json()['data']
    lista_cartas = []
    
    for carta in dados:
        # Pega o preço de mercado se estiver disponível na API
        preco = carta.get('tcgplayer', {}).get('prices', {}).get('holofoil', {}).get('market', "N/A")
        
        info = {
            "ID": carta.get('id'),
            "Nome": carta.get('name'),
            "Coleção": carta.get('set', {}).get('name'),
            "Raridade": carta.get('rarity', 'Não informada'),
            "Preço de Mercado ($)": preco
        }
        lista_cartas = [] # Criação da lista
        lista_cartas.append(info)
    
    # Salva tudo no CSV
    df = pd.DataFrame(lista_cartas)
    df.to_csv("cartas_pokemon.csv", index=False)
    print("Arquivo 'cartas_pokemon.csv' gerado com sucesso!")
else:
    print(f"Erro na API: {response.status_code}")
