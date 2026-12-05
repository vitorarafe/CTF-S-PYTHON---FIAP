
with open("nomes.txt", "r", encoding="utf-8") as arquivo:
    nomes = arquivo.read().splitlines()

enigma = ""

for nome in nomes:
    nome = nome.strip()

    if len(nome) == 12:
        enigma += nome[5]

print("Enigma:", enigma)
print("Flag: FIAP{" + enigma.lower() + "}")
