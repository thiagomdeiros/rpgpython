import random

tipos_monstros = ["Goblin", "Esqueleto", "Lobo Gigante", "Slime"]
locais_encontro = ["Caverna Escura", "Floresta Assombrada", "Ruínas"]

monstro_dict = {

    "Tipo": random.choice(tipos_monstros),
    "Local": random.choice(locais_encontro),

    "Vida": random.randint(10, 50),
    "Ataque": random.randint(1, 8)
}

print("\n MONSTRO ALEATÓRIO ENCONTRADO ")
print(f"Tipo: {monstro_dict['Tipo']}")
print(f"Local: {monstro_dict['Local']}")
print(f"Vida: {monstro_dict['Vida']}")
print(f"Ataque: {monstro_dict['Ataque']}")
