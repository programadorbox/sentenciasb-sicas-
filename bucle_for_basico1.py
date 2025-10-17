# bucle_for_basico1.py
# Autor: Angelo Garrido
# Objetivo: Practicar el uso de bucles for en Python con ejercicios básicos

# -----------------------------------------
# 1. Básico: imprime todos los números enteros del 0 al 100
# -----------------------------------------
print("Números del 0 al 100:")
for i in range(101):
    print(i)
print("-" * 40)

# -----------------------------------------
# 2. Múltiplos de 2: imprime todos los múltiplos de 2 entre 2 y 500
# -----------------------------------------
print("Múltiplos de 2 del 2 al 500:")
for i in range(2, 501, 2):
    print(i)
print("-" * 40)

# -----------------------------------------
# 3. Contando Vanilla Ice:
# Imprime los números del 1 al 100.
# Si es divisible por 5 imprime “ice ice”, si es divisible por 10 imprime “baby”.
# -----------------------------------------
print("Contando Vanilla Ice:")
for i in range(1, 101):
    if i % 10 == 0:
        print("baby")
    elif i % 5 == 0:
        print("ice ice")
    else:
        print(i)
print("-" * 40)

# -----------------------------------------
# 4. Wow. Número gigante a la vista:
# Suma los números pares del 0 al 500,000 e imprime la suma total.
# -----------------------------------------
print("Wow. Número gigante a la vista:")
suma_pares = 0
for i in range(0, 500001, 2):
    suma_pares += i
print("La suma total de los números pares del 0 al 500,000 es:", suma_pares)
print("-" * 40)

# -----------------------------------------
# 5. Regrésame al 3:
# Imprime los números positivos desde 2024 en cuenta regresiva de 3 en 3.
# -----------------------------------------
print("Regrésame al 3:")
for i in range(2024, 0, -3):
    print(i)
print("-" * 40)

# -----------------------------------------
# 6. Contador dinámico:
# Variables: numInicial, numFinal, multiplo.
# Imprime los números entre numInicial y numFinal que sean múltiplos de multiplo.
# -----------------------------------------
print("Contador dinámico:")

numInicial = 3
numFinal = 10
multiplo = 2

for i in range(numInicial, numFinal + 1):
    if i % multiplo == 0:
        print(i)

print("-" * 40)
print("✅ Fin del programa.")


# python bucle_for_basico1.py para iniciar 