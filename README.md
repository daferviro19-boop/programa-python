# Fase 5 - Evaluación Final POA

**Curso:** Fundamentos de Programación (213022) - UNAD
**Estudiante:** David Fernando Villamizar Rodríguez
**Problema elegido:** Problema 3 - Reabastecimiento de inventario

## Descripción
Programa en Python que recorre una matriz de inventario
[Código, Nombre, Stock actual, Stock mínimo] y calcula la
cantidad exacta a pedir de cada artículo.

## Lógica
- Si stock actual < stock mínimo: cantidad = mínimo - actual
- Si stock actual >= stock mínimo: cantidad = 0

## Estructuras utilizadas
Matriz, ciclo for, condicional if/else y funciones.

## Cómo ejecutarlo
    python inventario.py

## Salida esperada
    === INFORME DE REABASTECIMIENTO ===
    Cuaderno: pedir 10 unidades
    Lapicero: pedir 0 unidades
    Borrador: pedir 10 unidades
    Regla: pedir 0 unidades
    Marcador: pedir 7 unidades
    Carpeta: pedir 0 unidades
