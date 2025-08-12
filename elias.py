
palabras_prohibidas = ['tonto', 'feo', 'malo']

texto = "Ese niño es muy tonto y además feo. Qué malo que es."


for palabra in palabras_prohibidas:
    censura = '*' * len(palabra)
    texto = texto.replace(palabra, censura)

print(texto)
