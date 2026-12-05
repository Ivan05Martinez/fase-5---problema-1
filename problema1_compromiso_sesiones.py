# Problema 1 - Evaluación del nivel de compromiso de sesiones
# Curso: Fundamentos de Programación - UNAD
# Código: 213022

def clasificar_compromiso(duracion, clics):
    """Clasifica una sesión según su duración y número de clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """Recorre la matriz y muestra el ID y la clasificación de cada sesión."""
    print("\nINFORME DE COMPROMISO DE SESIONES")
    print("----------------------------------")
    print("{:<15} {}".format("ID CLIENTE", "CLASIFICACION"))
    print("----------------------------------")

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print("{:<15} {}".format(id_cliente, clasificacion))


def main():
    # Cada fila contiene: [ID del cliente, duración en segundos, número de clics]
    sesiones = [
        ["CLI001", 240, 12],
        ["CLI002", 45, 5],
        ["CLI003", 120, 2],
        ["CLI004", 150, 6],
        ["CLI005", 181, 9],
        ["CLI006", 60, 3]
    ]

    generar_informe(sesiones)


if __name__ == "__main__":
    main()
