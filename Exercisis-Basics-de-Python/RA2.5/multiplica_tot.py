# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Multiplica tots els elements d'una llista
# Especificacions d'entrada: Llista de números

# Creem la funció multiplica_tot
def multiplica_tot(*nombres):
    # Retorna el producte de tots els nombres donats
    resultat = 1
    # Creem un bucle per multiplicar tots els nombres
    for n in nombres:
        resultat *= n
    return resultat
