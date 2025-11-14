import random

# Opções
racas = ["Humano", "Elfo", "Anão", "Meio-Orc", "Gnomo"]
classes = ["Guerreiro(a)", "Mago(a)", "Ladino(a)", "Clérigo", "Bárbaro(a)"]

nomes_inicio = ["Zil", "Gro", "Bel", "Tor", "Fim"]
nomes_fim = ["garr", "dorn", "fast", "wick", "bul"]
print()

print(" FORJA DE HERÓIS ")
print()
print("Estamos criando um novo aventureiro....")

# Escolhas
raca_heroi = random.choice(racas)
classe_heroi = random.choice(classes)
nome_heroi = f"{random.choice(nomes_inicio)}{random.choice(nomes_fim)}"

# Ficha
ficha_final = {
    "Nome": nome_heroi,
    "Raça": raca_heroi,
    "Classe": classe_heroi,

    "Força": random.randint(3, 18),
    "Inteligência": random.randint(3, 18),
    "Destreza": random.randint(3, 18),
    "Carisma": random.randint(3, 18)
}

# Card
print("\n FICHA PRONTA! ")
print(f"Nome: {ficha_final['Nome']}")
print(f"Raça: {ficha_final['Raça']}")
print(f"Classe: {ficha_final['Classe']}")
print()
print(" Status ")
print(f"Força: {ficha_final['Força']}")
print(f"Inteligência: {ficha_final['Inteligência']}")
print(f"Destreza: {ficha_final['Destreza']}")
print(f"Carisma: {ficha_final['Carisma']}")

print()


# MOCHILA

itens_iniciais = ["Poção", "Adaga Velha", "Escudo", "Maçã", "Mapa Antigo"]

mochila_heroi = []

for i in range(3):
    item_sorteado = random.choice(itens_iniciais)
    mochila_heroi.append(item_sorteado)

ficha_final["Inventário"] = mochila_heroi

print(" Inventário ")
print(ficha_final['Inventário'])
print()
print()
