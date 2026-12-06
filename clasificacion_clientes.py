
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante: José Jefferson Montenegro Rojas
# Problema 1: Clasificación del nivel de compromiso de clientes

# Matriz de sesiones: ID, duración en segundos y clics
sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 4],
    [105, 50, 10]
]

# Función para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Presentación del informe
print("=" * 50)
print("INFORME DE COMPROMISO DE CLIENTES")
print("=" * 50)

# Recorrido de la matriz
for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente, "| Compromiso:", clasificacion)

print("=" * 50)
print("Fin del informe")
