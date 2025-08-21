import math

numero = -4

try:
    raiz = math.sqrt(numero)
except ValueError:
    print("Número negativo! Usando cmath para raiz complexa.")
    import cmath
    raiz = cmath.sqrt(numero)

print("Raiz quadrada:", raiz)
