def ler_arquivo_jogadores(nome_arquivo):
    lista_jogadores = []
    
    arquivo = open(nome_arquivo, "r", encoding="utf-8")
    
    for linha in arquivo:
        dados = linha.strip().split(";")
        
        if len(dados) == 5:
            dicionario_jogador = {
                "nome": dados[0],
                "classe": dados[1],
                "kills": int(dados[2]),
                "deaths": int(dados[3]),
                "dano": int(dados[4])
            }
            lista_jogadores.append(dicionario_jogador)
            
    arquivo.close()
    return lista_jogadores

def calcular_kda(kills, deaths):
    if deaths == 0:
        return float(kills)
    
    resultado = kills / deaths
    return resultado

def filtrar_por_classe(lista, classe_escolhida):
    filtrados = []
    for jogador in lista:
        if jogador["classe"] == classe_escolhida:
            filtrados.append(jogador)
    return filtrados


todos_jogadores = ler_arquivo_jogadores("partida.txt")

maior_dano_valor = -1
nome_maior_dano = ""

for j in todos_jogadores:
    if j["dano"] > maior_dano_valor:
        maior_dano_valor = j["dano"]
        nome_maior_dano = j["nome"]

print("--- DESTAQUES DA PARTIDA ---")
print("Jogador com maior dano:", nome_maior_dano, "com", maior_dano_valor, "de dano.")


soma_kills = 0
for j in todos_jogadores:
    soma_kills = soma_kills + j["kills"]

media = soma_kills / len(todos_jogadores)
print("Média de kills da partida:", round(media, 2))

print("\nJogadores de Elite (KDA > 2.0):")
for j in todos_jogadores:
    valor_kda = calcular_kda(j["kills"], j["deaths"])
    
    if valor_kda > 2.0:
        nome_maiusculo = j["nome"].upper()
        print("-", nome_maiusculo, "(KDA:", round(valor_kda, 2), ")")

print("\nExemplo de filtro (Magos encontrados):")
apenas_magos = filtrar_por_classe(todos_jogadores, "Mago")
for m in apenas_magos:
    print(m["nome"])
