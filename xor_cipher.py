import random

def gen_llave(largo):
    llave = []
    for i in range(largo):
        llave.append(random.randint(0, 1))
    return llave  # El return debe estar fuera del for

def cifrar(texto, llave):
    resultado = ""
    for i in range(len(texto)):
        resultado += chr(ord(texto[i]) ^ llave[i])
    return resultado

texto = "hola"
llave = gen_llave(len(texto))

cifrado = cifrar(texto, llave)
descifrado = cifrar(cifrado, llave)

print("Llave:", llave)
print("Texto cifrado:", cifrado)
print("Texto descifrado:", descifrado)


