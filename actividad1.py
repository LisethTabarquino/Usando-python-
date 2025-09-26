# ----------------------------
# ACTIVIDAD 1 - FUNDAMENTOS DE PYTHON
# ----------------------------

# Paso 1: Sintaxis básica y operaciones simples
print("Hola soy Liz, estoy aprendiendo a usar Python")

a = 10
b = 3.5
c = "Liz"

# Operaciones básicas
print("Suma:", a + b)
print("Concatenación:", "Hola " + c)

# ----------------------------
# Paso 2: Condicionales y bucles
# ----------------------------

# Programa que pide un número y dice si es par o impar
num = int(input("Escribe un número: "))
if num % 2 == 0:
    print("Es par")
else:
    print("Es impar")

# Bucle con cuadrados
for i in [1, 2, 3, 4, 5]:
    print(i, "al cuadrado es", i**2)

# Diccionario con información de contacto
contacto = {"nombre": "Liz", "correo": "cocoandliseth@gmail.com"}
for clave, valor in contacto.items():
    print(clave, ":", valor)

# ----------------------------
# Paso 3: Scripts de resolución de problemas
# ----------------------------

# Calculadora básica
print("Calculadora")
a = int(input("Número 1: "))
b = int(input("Número 2: "))
operacion = input("Elige operación (+, -, *, /): ")

if operacion == "+":
    print("Resultado:", a + b)
elif operacion == "-":
    print("Resultado:", a - b)
elif operacion == "*":
    print("Resultado:", a * b)
elif operacion == "/":
    if b != 0:
        print("Resultado:", a / b)
    else:
        print("Error: división entre 0")

# ----------------------------
# Paso 4: Juego de adivinanza
# ----------------------------
import random
secreto = random.randint(1, 10)

while True:
    intento = int(input("Adivina el número (1-10): "))
    if intento == secreto:
        print("¡Correcto! Adivinaste.")
        break
    elif intento < secreto:
        print("El número secreto es MAYOR")
    else:
        print("El número secreto es MENOR")

        