# Herramienta para evaluar el nivel de compromiso de sesiones de los clientes
# Formato por fila: [ID del Cliente, Duración de la sesión (segundos), Número de clics]
# Los clics representan las interacciones que el cliente realiza durante la sesión,
# como hacer clic en productos, botones, enlaces o secciones de la plataforma.
# Sirven para medir el nivel de actividad e interés del cliente.

def clasificar_compromiso(duracion, clics):
    """
    Calcula la clasificación de compromiso de una sesión
    a partir de su duración y número de clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Crear matriz vacía
sesiones = []

# Pedir cantidad de sesiones (mínimo 5)
cantidad = int(input("¿Cuántas sesiones desea registrar? (mínimo 5): "))

while cantidad < 5:
    print("Debe registrar al menos 5 sesiones.")
    cantidad = int(input("¿Cuántas sesiones desea registrar? (mínimo 5): "))

# Llenar la matriz con datos ingresados por el usuario
for i in range(cantidad):
    print(f"\nSesión {i + 1}:")
    id_cliente = input("Ingrese el ID del cliente: ")
    duracion = int(input("Ingrese la duración de la sesión (en segundos): "))
    clics = int(input("Ingrese el número de clics realizados por el cliente durante la sesión (interacciones en la plataforma): "))

    sesiones.append([id_cliente, duracion, clics])

# Mostrar informe
print("\nInforme de Compromiso de Sesiones")
print("----------------------------------")
print("ID Cliente | Clasificación")
print("----------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"{id_cliente} | {clasificacion}")