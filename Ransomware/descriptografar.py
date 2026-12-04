import pyaes

file_name = "ctfoto.pyransom"   # troque pelo nome exato do arquivo baixado
with open(file_name, "rb") as file:
    file_data = file.read()

key = b"0143256879fravtr"
aes = pyaes.AESModeOfOperationCTR(key)
decrypt_data = aes.decrypt(file_data)

new_file_name = "imagem_descriptografada.jpg"
with open(new_file_name, "wb") as new_file:
    new_file.write(decrypt_data)

print("Salvo em:", new_file_name)