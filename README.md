# Evaluación Final POA – Fase 5 | Fundamentos de Programación (213022)

* **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Programa:** Ingeniería de Sistemas
* **Curso:** Fundamentos de Programación (Código: 213022)
* **Estudiante:** Santiago Soltelo
* **Identificación:** 1000614248
* **Grupo:** 213022B_2204
* **Tutora:** Diana Carolina Ortega Orozco

## Problema desarrollado
**Problema 1 (Anexo 4):** Evaluación del nivel de compromiso de sesiones de clientes (`Alto`, `Medio` o `Bajo`) a partir de una matriz con el formato `[ID del Cliente, Duración de la sesión en segundos, Número de clics]`.

## Estructura del repositorio
* `evaluacion_fase5.py`: Código fuente en Python con funciones modulares, estructuras condicionales y ciclos `for`.
* `README.md`: Documentación general del proyecto.

## Ejecución
```bash
python evaluacion_fase5.py
```

## Funciones principales
* `validar_sesion(sesion)`: valida el formato y que los valores no sean negativos.
* `clasificar_compromiso(duracion, clics)`: aplica los condicionales y retorna `Alto`, `Medio` o `Bajo`.
* `evaluar_sesiones(matriz)`: recorre la matriz con un ciclo `for` y clasifica cada sesión.
* `contar_niveles(resultados)`: resume cuántas sesiones hay por nivel.
* `mostrar_resultados(resultados, conteo)`: imprime el detalle y el resumen.
