# 🃏 Pokémon TCG Data Extractor

Um script em Python simples e eficiente para consultar dados da API oficial de Pokémon TCG (Trading Card Game), extrair informações de cartas específicas e exportar os resultados diretamente para um arquivo CSV.

## 🚀 O que ele faz
* Conecta-se à API oficial do Pokémon TCG utilizando uma chave de acesso segura.
* Realiza buscas personalizadas por nome de Pokémon (ex: Pikachu, Charizard).
* Extrai dados essenciais da carta: ID único, Nome, Coleção (Set), Raridade e o Preço Médio de Mercado (via TCGPlayer).
* Trata automaticamente cartas que não possuem preço cadastrado para evitar erros.
* Salva e exporta todas as informações estruturadas em um arquivo `cartas_pokemon.csv`.

## 📦 Dependências
Para rodar este projeto, você precisará do **Python 3.x** instalado e das seguintes bibliotecas de terceiros:

* `requests`: Para fazer as requisições HTTP e conversar com a API.
* `pandas`: Para estruturar os dados em tabelas e gerar o arquivo CSV de forma rápida.

### Como instalar as dependências:
Abra o seu terminal e execute o comando abaixo:
```bash
pip install requests pandas
```

## 🔑 Pré-requisitos
Antes de rodar o código, você precisa de uma chave gratuita da API:
1. Acesse o site oficial [pokemontcg.io](https://pokemontcg.io).
2. Crie uma conta gratuita e faça login.
3. Vá até o seu painel de desenvolvedor e gere uma **API Key**.
4. Abra o arquivo `main.py` e substitua `"Colocar Chave Aqui" ` pela chave que você gerou.

## ⚙️ Como funciona
O script utiliza a biblioteca `requests` para enviar uma requisição `GET` para o endpoint `/v2/cards` da API, passando o nome do Pokémon como filtro nos parâmetros. 

Após receber a resposta em formato JSON, o código percorre a lista de cartas recebidas, filtra apenas os campos desejados dentro de dicionários aninhados e utiliza o `pandas` para transformar essa lista de dados brutos em uma planilha CSV formatada.

## 🏃 Como rodar o projeto

1. Garanta que as dependências estão instaladas e que sua chave da API já foi inserida no código.
2. Salve o código do script com o nome `main.py`.
3. Abra o terminal na mesma pasta onde o arquivo foi salvo.
4. Execute o comando:
```bash
python main.py
```
5. Assim que o script terminar de rodar, uma mensagem de sucesso aparecerá e o arquivo `cartas_pokemon.csv` será gerado automaticamente na mesma pasta.


---

## 📌 Próximos Passos (Roadmap)

Aqui estão as funcionalidades planejadas para as próximas versões deste projeto:

- [ ] **Interface de Linha de Comando (CLI):** Permitir que o usuário digite o nome do Pokémon direto no terminal ao invés de alterar o código.
- [ ] **Interface de Usuario (GUI):** Prover uma interface grafica para que seja feita as requisicoes
- [ ] **Download da Imagem:** Baixar e salvar automaticamente a imagem em alta definição da carta mais valiosa encontrada.
- [ ] **Histórico de Preços:** Fazer o script rodar diariamente para criar um gráfico de variação de preço da mesma carta ao longo do tempo.
- [ ] **Suporte a Decks Completos:** Adicionar uma função para passar uma lista de cartas (um deck) e calcular o preço total para montá-lo no mundo real.
- [ ] **Sugestao de Decks:** Adicionar uma requisicao de sugestao de decks com base em algum parametro pre definido
- [ ] **
- [ ] **Notificação no Discord/Telegram:** Enviar um alerta automatizado caso o preço de uma carta monitorada caia abaixo de um valor X.
