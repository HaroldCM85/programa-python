# programa-python

Solución del **Problema 4** de la *Fase 5 - Evaluación Final POA* del curso
Fundamentos de Programación (213022) de la UNAD.

**Estudiante:** Jarol Yesith Cuartas Molina · **Grupo:** 213022_279

## ¿Qué hace el programa?

Una videoteca digital guarda su catálogo en una matriz con el formato
`[Título, Año de lanzamiento, Calificación (1 a 10), Género]`.
El programa cuenta cuántos títulos cumplen **al mismo tiempo**:

- calificación mayor o igual a un umbral, y
- año de lanzamiento mayor o igual a un año límite.

Primero hace la consulta con los criterios definidos en el código
(calificación ≥ 8.0 y año ≥ 2015) y después permite probar otros criterios,
validando que la calificación esté entre 1 y 10 y el año entre 1900 y 2026.

## Cómo ejecutarlo

Se necesita Python 3. Desde la carpeta del repositorio:

```bash
python3 Problema_04_JarolCuartas.py
```

## Funciones

| Función | Qué hace |
|---|---|
| `cumple_criterios()` | Revisa si un título cumple los dos criterios. |
| `contar_titulos()` | Recorre la matriz y cuenta los títulos que cumplen. |
| `mostrar_catalogo()` | Imprime el catálogo con la columna «¿Cumple?». |
| `mostrar_total()` | Imprime el total de títulos que cumplen. |
| `leer_calificacion()` | Pide una calificación válida (1 a 10). |
| `leer_anio()` | Pide un año válido (1900 a 2026). |
| `main()` | Ejecuta la consulta principal y las consultas del usuario. |

## Resultado con los criterios por defecto

```
Total de títulos que cumplen ambos criterios: 5 de 9
```
