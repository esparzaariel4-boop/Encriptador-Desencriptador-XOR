import random 

print("Hola este es un programa que es un Encriptador / Desencriptador XOR")

def gen_llave():
    lallave=random.randint(0,1)
    key=str(lallave)
    return key

def EncryptDencrypt(input,llave):
    resultado=""
    for char in input:
        resultado+=chr(ord(char)^ord(llave))
    return resultado

llave=gen_llave()
cifrador=EncryptDencrypt("hola", llave)
descifrado= EncryptDencrypt(cifrador,llave)
print("Cidrado: ", cifrador)
print("Descifrado",descifrado)


