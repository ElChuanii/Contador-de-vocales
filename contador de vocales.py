
palabra = input("Escribe una palabra")
vocales = "aeiouAEIOU"
contador = 0

for i in palabra:
    if i in vocales:
        contador += 1

print (contador)
