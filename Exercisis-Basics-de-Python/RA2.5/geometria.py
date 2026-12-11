# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Funcions de geometria
# Especificacions d'entrada: Numeros Enters o Decimals

# Importem el mòdul math per utilitzar la constant pi
import math

# Creem la funció area_quadrat
def area_quadrat(costat):
    return costat ** 2

# Creem la funció area_cercle
def area_cercle(radi):
    return math.pi * radi ** 2

# Creem la funció area_rectangle
def area_rectangle(base, altura):
    return base * altura
