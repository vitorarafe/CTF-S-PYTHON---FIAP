flag = ""
with open("passwd.txt", encoding="utf-8") as f:
    for linha in f:
        campos = linha.strip().split(":")
        if campos[-1].endswith("false"):
            flag += campos[0][2]

print(flag)