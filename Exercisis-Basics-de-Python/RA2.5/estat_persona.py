# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Determina l'estat d'una persona
# Especificacions d'entrada: Edat de la persona

# Creem la funció estat_persona
def estat_persona(edat):
    # Determina l'estat d'una persona segons la seva edat
    # Si té menys de 18 anys, és menor d'edat
    if edat < 18:
        estat = "Menor d'edat"
        descripcio = "Té menys de 18 anys."
    # Si té entre 18 i 64 anys, és adult
    elif edat < 65:
        estat = "Adult"
        descripcio = "Té entre 18 i 64 anys."
    # Si té 65 anys o més, és jubilat
    else:
        estat = "Jubilat"
        descripcio = "Té 65 anys o més."
    # Retorna l'estat i la descripció 
    return estat, descripcio
