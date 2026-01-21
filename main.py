vitorias = int(input("Informe a quantidade de vitórias do personagem:"))
derrotas = int(input("Informe a quantidade de derrotas do personagem:"))

def calcular_rank(vitorias, derrotas):
    # Calcula o saldo de vitórias
    saldo_vitorias = vitorias - derrotas

    # Define o nível com base nas vitórias
    if vitorias < 10:
        nivel = "Ferro"
    elif vitorias <= 20:
        nivel = "Bronze"
    elif vitorias <= 50:
        nivel = "Prata"
    elif vitorias <= 80:
        nivel = "Ouro"
    elif vitorias <= 90:
        nivel = "Diamante"
    elif vitorias <= 100:
        nivel = "Lendário"
    else:
        nivel = "Imortal"

    return saldo_vitorias, nivel

saldo, nivel = calcular_rank(vitorias, derrotas)

print(f"O Herói tem de saldo de {saldo} está no nível de {nivel}")
