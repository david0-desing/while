contraseña = input("Ingresa una contraseña con más de 8 caracteres: ")
while True:
    contador = 0
    for c in contraseña:
        contador += 1
    if contador > 8:
        break
    else:
        print("Contraseña incorrecta, intenta nuevamente...")
        contraseña = input("Ingresa una contraseña con más de 8 caracteres: ")
print("\nContraseña guardada")