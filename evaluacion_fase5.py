"""
Evaluación Final POA - Fase 5
Fundamentos de Programación (213022) - UNAD
Estudiante: Santiago Soltelo
Identificación: 1000614248
Grupo: 213022B_2204
Tutora: Diana Carolina Ortega Orozco

Problema 1 (Anexo 4): Nivel de compromiso de sesiones de clientes.

Cada sesión se representa como: [ID del Cliente, Duración (segundos), Número de clics]
Resultado: "Alto", "Medio" o "Bajo".

NOTA: Los umbrales están definidos como constantes al inicio. Ajústalos
a los valores exactos que indique el enunciado del Anexo 4.
"""

# ---------------------------------------------------------------------------
# Umbrales (AJUSTAR según el Anexo 4)
# ---------------------------------------------------------------------------
DURACION_ALTA = 300   # segundos
CLICS_ALTOS = 20
DURACION_MEDIA = 120  # segundos
CLICS_MEDIOS = 8


def validar_sesion(sesion):
    """Verifica que la sesión tenga 3 datos y que duración y clics no sean negativos."""
    if len(sesion) != 3:
        return False
    _, duracion, clics = sesion
    if duracion < 0 or clics < 0:
        return False
    return True


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Medio' o 'Bajo' según duración y clics."""
    if duracion >= DURACION_ALTA and clics >= CLICS_ALTOS:
        return "Alto"
    elif duracion >= DURACION_MEDIA and clics >= CLICS_MEDIOS:
        return "Medio"
    else:
        return "Bajo"


def evaluar_sesiones(matriz):
    """Recorre la matriz y devuelve una lista de [ID, nivel] por sesión válida."""
    resultados = []
    for sesion in matriz:
        if not validar_sesion(sesion):
            print(f"Sesión inválida omitida: {sesion}")
            continue
        id_cliente, duracion, clics = sesion
        nivel = clasificar_compromiso(duracion, clics)
        resultados.append([id_cliente, nivel])
    return resultados


def contar_niveles(resultados):
    """Cuenta cuántas sesiones hay por cada nivel de compromiso."""
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}
    for _, nivel in resultados:
        conteo[nivel] += 1
    return conteo


def mostrar_resultados(resultados, conteo):
    """Imprime el detalle por cliente y el resumen final."""
    print("=" * 40)
    print("EVALUACIÓN DE COMPROMISO DE SESIONES")
    print("=" * 40)
    for id_cliente, nivel in resultados:
        print(f"Cliente {id_cliente}: compromiso {nivel}")
    print("-" * 40)
    for nivel in ("Alto", "Medio", "Bajo"):
        print(f"{nivel}: {conteo[nivel]} sesión(es)")


def main():
    # Matriz de ejemplo: [ID del Cliente, Duración en segundos, Número de clics]
    sesiones = [
        [101, 420, 35],
        [102, 150, 10],
        [103, 45, 2],
        [104, 310, 25],
        [105, 200, 5],
    ]
    resultados = evaluar_sesiones(sesiones)
    conteo = contar_niveles(resultados)
    mostrar_resultados(resultados, conteo)


if __name__ == "__main__":
    main()
