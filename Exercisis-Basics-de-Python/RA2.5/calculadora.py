# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Creem una funció que fa de calculadora
# Especificacions d'entrada: Numeros Enters o Decimals

# Creem la funció calculadora
def suma(a, b):
    return a + b


def resta(a, b):
    return a - b


def multiplicacio(a, b):
    return a * b


def divisio(a, b):
    if b == 0:
        return "Error: no es pot dividir per zero"
    return a / b
