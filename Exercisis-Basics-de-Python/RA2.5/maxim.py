# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Troba el màxim d'una llista de números
# Especificacions d'entrada: Llista de números

# Creem la funció maxim
def maxim(a, b, c):
    # Compara si a és major o igual que b i c, si és així retorna a
    if a >= b and a >= c:
        return a
    # Compara si b és major o igual que c, si és així retorna b
    elif b >= c:
        return b
    # Si cap de les condicions anteriors es compleix, retorna c
    return c

