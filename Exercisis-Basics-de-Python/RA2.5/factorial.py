# Administració de Sistemes Informàtics en Xarxa
# Autor: Leon Clark Deyes
# Data: 09/12/2026
# Versió: 1.0
#
# Descripció: Calcula la factorial d'un numero
# Especificacions d'entrada: Numero enter

# Creem la funció factorial
def factorial(n):
    # Comprovem si el número és 0, ja que la factorial de 0 és 1
    if n == 0:
        return 1
    # Si el número és positiu, calculem la factorial de manera recursiva
    return n * factorial(n - 1)
