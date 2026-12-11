# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Filtra els nombres parells d'una llista
# Especificacions d'entrada: Llista de números

# Creem la funció filtra_parells
def filtra_parells(llista):
    # Retorna una nova llista amb els nombres parells de la llista original
    return [n for n in llista if n % 2 == 0]
