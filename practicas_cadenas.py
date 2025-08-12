
# =========================
# PRACTICAS DE CADENAS EN PYTHON
# Niveles: Básico, Intermedio y Desafío
# =========================

# 🟢 NIVEL 1 - BÁSICO

# 1. Convertir texto a mayúsculas, minúsculas, título y capitalizado
frase = "Me gusta programar en python"
print(frase.upper())         # MAYÚSCULAS
print(frase.lower())         # minúsculas
print(frase.title())         # Título Capitalizado Por Palabras
print(frase.capitalize())    # Solo primera letra en mayúscula

# 2. Eliminar espacios en blanco al principio y final
texto = "    Esto es una cadena con espacios    "
print("Original:", texto)
print("Limpio:", texto.strip())

# 3. Reemplazar una palabra por otra
mensaje = "Hoy aprendí Python"
nuevo_mensaje = mensaje.replace("Python", "Java")
print(nuevo_mensaje)

# 4. Concatenar dos cadenas
nombre = "Luis"
apellido = "Magallanes"
nombre_completo = nombre + " " + apellido
print(nombre_completo)

# 5. Separar texto por comas y convertirlo en lista
lenguajes = "Python, Java, C++, JavaScript"
lista = lenguajes.split(", ")
print(lista)

# 🟡 NIVEL 2 - INTERMEDIO

import random

# 6. Elegir un lenguaje al azar
elegido = random.choice(lista)
print(f"El lenguaje elegido al azar es: {elegido}")

# 7. Adivinar palabra con pista en mayúsculas
palabra = "Python"
print("Pista:", palabra.upper())
respuesta = input("¿Qué palabra creés que es? (en minúscula): ")
if respuesta == palabra.lower():
    print("¡Correcto!")
else:
    print("Incorrecto, era:", palabra)

# 8. Generar una frase usando un número aleatorio
nombre = "Ana"
edad = random.randint(18, 40)
print(f"{nombre} tiene {edad} años")

# 🔴 NIVEL 3 - DESAFÍOS

# 9. Censurar palabras prohibidas en una frase
frase = input("Escribí una frase (palabras censuradas: 'tonto', 'feo'): ")
frase_censurada = frase.replace("tonto", "***").replace("feo", "***")
print("Frase censurada:", frase_censurada)

# 10. Invertir las palabras de una frase
frase = "Me gusta programar en Python"
palabras = frase.split()
invertidas = palabras[::-1]
print("Frase invertida:", " ".join(invertidas))

# 11. Contar cuántas vocales hay en una frase
frase = input("Escribí una frase: ").lower()
vocales = "aeiou"
conteo = {v: frase.count(v) for v in vocales}
print("Cantidad de vocales:", conteo)
