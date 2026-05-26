# Matriz con datos de sesiones de clientes
sesiones = [
    [101, 240, 10],
    [102, 45, 2],
    [103, 120, 5],
    [104, 300, 12],
    [105, 50, 1]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Informe final
print("INFORME DE COMPROMISO DE CLIENTES")
print("--------------------------------")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente,
          "- Clasificación:", clasificacion)
