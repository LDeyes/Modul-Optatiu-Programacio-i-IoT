# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Mòduls amb alies
# Especificacions d'entrada: Cadena de text

# Creem la funció majuscules
def majuscules(text):
    return text.upper()

# Creem la funció minuscules
def minuscules(text):
    return text.lower()

# Creem la funció capitalitza
def capitalitza(text):
    # Primera lletra de la frase en majúscula, la resta en minúscula
    return text.capitalize()

# Creem la funció titol
def titol(text):
    # Primera lletra de cada paraula en majúscula
    return text.title()