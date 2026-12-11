# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 01/12/2026
# Versió: 1.0
#
# Descripció: Fitxer principals per les funcions 
# Especificacions d'entrada: Funcions creades a arxius externs

# Importem les funcions dels arxius externs
from saluda import saluda
from suma import suma
from area_rectangle import area_rectangle
from es_parell import es_parell
from saluda_nom import saluda_nom
from multiplica_tot import multiplica_tot
from maxim import maxim
from factorial import factorial
from estat_persona import estat_persona
from filtra_parells import filtra_parells

# Cridem la funció saluda() tres vegades
print("--- 1. saluda() tres vegades ---")
saluda()
saluda()
saluda()

# Cridem la funció suma() amb diferents parelles de números
print("\n--- 2. Suma de parelles ---")
print(suma(2, 3))
print(suma(10, 20))
print(suma(-5, 7))

# Cridem la funció area_rectangle() amb diferents dimensions
print("\n--- 3. Àrees de rectangles ---")
print("Àrea 3x4:", area_rectangle(3, 4))
print("Àrea 5x10:", area_rectangle(5, 10))
print("Àrea 8x2:", area_rectangle(8, 2))

# Cridem la funció es_parell() amb diferents números
print("\n--- 4. Nombres parells ---")
for x in [1, 2, 3, 4, 5, 6]:
    print(f"El número {x} és parell: {es_parell(x)}")

# Cridem la funció saluda_nom() amb diferents noms
print("\n--- 5. Saluda noms ---")
saluda_nom("Joan")
saluda_nom()
saluda_nom("Laia")

# Cridem la funció multiplica_tot() amb diferents conjunts de números
print("\n--- 6. Multiplica tot ---")
print(multiplica_tot(2, 3, 4))
print(multiplica_tot(5, 10))

# Cridem la funció maxim() amb diferents trios de números
print("\n--- 7. Màxim de trios ---")
print(maxim(3, 7, 5))
print(maxim(10, 2, 8))
print(maxim(1, 1, 1))

# Cridem la funció factorial() amb diferents números
print("\n--- 8. Factorials ---")
for n in [0, 3, 5]:
    print(f"factorial({n}) = {factorial(n)}")

# Cridem la funció estat_persona() amb diferents edats
print("\n--- 9. Estat de persona ---")
for edat in [12, 25, 70]:
    estat, descripcio = estat_persona(edat)
    print(f"Edat {edat}: {estat} - {descripcio}")

# Cridem la funció filtra_parells() amb diferents llistes de números
print("\n--- 10. Filtra parells ---")
print(filtra_parells([1, 2, 3, 4, 5, 6]))
print(filtra_parells([10, 15, 20, 25, 30]))