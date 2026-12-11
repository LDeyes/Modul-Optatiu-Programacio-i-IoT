# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 11/12/2026
# Versió: 1.0
#
# Descripció: Funció per llançar un dau de 6 cares
# Especificacions d'entrada: Numero aleatori entre 1 i 6

# Importem el mòdul random per generar números aleatoris
import random

# Creem la funció llenca_dau que retorna un número aleatori entre 1 i 6
def llenca_dau():
    return random.randint(1, 6)

# Creem la funció llenca_dau_n_vegades que llença el dau n vegades i mostra els resultats
def llenca_dau_n_vegades(n):
    """Llença el dau n vegades, mostra els resultats i retorna la mitjana."""
    total = 0
    for i in range(1, n + 1):
        resultat = llenca_dau()
        print(f"Tirada {i}: {resultat}")
        total += resultat
    mitjana = total / n
    print(f"Mitjana després de {n} tirades: {mitjana:.2f}")
    return mitjana
