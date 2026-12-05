
import hashlib

# 1. Ler o arquivo com os dados
with open("hashes.txt", "r", encoding="utf-8") as arquivo:
    linhas = arquivo.read().splitlines()

# 2. Extrair o terceiro caractere de cada linha
hash_md5 = ""

for linha in linhas:
    if len(linha) >= 3:
        hash_md5 += linha[2]

print("[+] Hash encontrado:", hash_md5)

# 3. Procurar a senha em uma wordlist
with open("rockyou.txt", "r", encoding="latin-1") as arquivo:
    for senha in arquivo:
        senha = senha.strip()

        resultado = hashlib.md5(
            senha.encode("utf-8")
        ).hexdigest()

        if resultado == hash_md5.lower():
            print("[+] Senha encontrada:", senha)
            print("[+] FLAG: FIAP{" + senha + "}")
            break
    else:
        print("[-] Senha não encontrada na wordlist.")
