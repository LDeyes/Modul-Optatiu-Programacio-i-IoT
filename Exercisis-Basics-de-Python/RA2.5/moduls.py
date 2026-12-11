# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Fitxer de moduls Python
# Especificacions d'entrada: Crida de funcions Python

# Importem els mòduls necessaris
import random                  # Mòdul estàndard d'aleatorietat (aquí no es fa servir directament)
import calculadora             # Mòdul propi: operacions matemàtiques bàsiques
import geometria               # Mòdul propi: càlculs d'àrees
import textos as tx            # Mòdul propi de text, carregat amb l'àlies "tx"
from conversions import celsius_a_fahrenheit, fahrenheit_a_celsius  # Només les 2 funcions de temperatures
from dau import llenca_dau, llenca_dau_n_vegades                    # Funcions per llançar el dau


# ---------- 1. Mòdul calculadora ----------
print("=" * 40)                                       # Línia decorativa de 40 "="
print("1. MÒDUL CALCULADORA")                         # Títol de l'activitat
print("=" * 40)                                       # Línia decorativa de tancament
print("10 + 5 =", calculadora.suma(10, 5))            # Crida a suma i mostra el resultat
print("10 - 5 =", calculadora.resta(10, 5))           # Crida a resta
print("10 * 5 =", calculadora.multiplicacio(10, 5))   # Crida a multiplicació
print("10 / 5 =", calculadora.divisio(10, 5))         # Divisió exacta (2.0)
print("7 / 2  =", calculadora.divisio(7, 2))          # Divisió amb decimals (3.5)
print("4 / 0  =", calculadora.divisio(4, 0))          # Divisió entre zero on la funció ha de mostrar l'error (No es pot dividir entre zero)


# ---------- 2. Mòdul conversions ----------
print("\n" + "=" * 40)                                # \n deixa una línia en blanc abans del títol
print("2. CONVERSIÓ DE TEMPERATURES")                 # Títol de l'activitat
print("=" * 40)

for c in [0, 25, 100, -10]:                           # Recorrem una llista de temperatures en °C
    print(f"{c} °C = {celsius_a_fahrenheit(c):.2f} °F")  # Convertim i mostrem amb 2 decimals

for f in [32, 77, 212, 14]:                           # Recorrem una llista de temperatures en °F
    print(f"{f} °F = {fahrenheit_a_celsius(f):.2f} °C")  # Convertim i mostrem amb 2 decimals


# ---------- 3. Mòdul geometria (dades de l'usuari) ----------
print("\n" + "=" * 40)
print("3. MÒDUL GEOMETRIA")                           # Títol de l'activitat
print("=" * 40)

costat = float(input("Costat del quadrat: "))         # Demanem el costat i el convertim a float
print(f"Àrea del quadrat: {geometria.area_quadrat(costat):.2f}")  # Calculem i mostrem l'àrea

radi = float(input("Radi del cercle: "))              # Demanem el radi com a float
print(f"Àrea del cercle: {geometria.area_cercle(radi):.2f}")      # Calculem i mostrem l'àrea

base = float(input("Base del rectangle: "))           # Demanem la base com a float
altura = float(input("Altura del rectangle: "))       # Demanem l'altura com a float
print(f"Àrea del rectangle: {geometria.area_rectangle(base, altura):.2f}")  # Calculem i mostrem l'àrea


# ---------- 4. Mòdul random ----------
print("\n" + "=" * 40)
print("4. MÒDUL RANDOM (DAU)")                        # Títol de l'activitat
print("=" * 40)
print("Un sol llançament:", llenca_dau())             # Un llançament: número de l'1 al 6
print()                                               # Línia en blanc
llenca_dau_n_vegades(10)                              # Fa 10 llançaments i els mostra ella mateixa


# ---------- 5. Mòdul textos amb àlies ----------
print("\n" + "=" * 40)
print("5. MÒDUL TEXTOS (ÀLIES tx)")                   # Títol de l'activitat
print("=" * 40)
frases = [                                            # Llista de frases per provar les funcions
    "bon dia a tothom",
    "PYTHON és MOLT divertit",
    "avui farem pràctiques de mòduls",
]

for frase in frases:                                  # Recorrem cada frase de la llista
    print("Original:     ", frase)                    # La frase tal com és
    print("Majúscules:   ", tx.majuscules(frase))     # Tot en majúscules
    print("Minúscules:   ", tx.minuscules(frase))     # Tot en minúscules
    print("Capitalitzada:", tx.capitalitza(frase))    # Només la primera lletra en majúscula
    print("Tipus títol:  ", tx.titol(frase))          # Inicial majúscula a cada paraula
    print() # Línea en blanc per separar les frases                 