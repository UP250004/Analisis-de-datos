nombres = ['Ana', 'Luis', 'Carlos', 'Marta']
materias = ['Matematicas', 'Fisica', 'Quimica', 'Biologia']
calificaciones = [
    [10, 9, 8, 7],
    [9, 7, 6, 8],
    [8, 9, 5, 9],
    [7, 8, 9, 10]
]
F = len(calificaciones)
C = len(calificaciones[0])
# 1. Imprimir encabezados de materias (Alineados a la derecha con 12 espacios)
print(f"{'':<12}", end="")
for m in materias:
    print(f"{m:>12}", end="")
print(f"{'Promedio':>12}") # Encabezado de la última columna
# 2. Imprimir filas de alumnos, sus notas y su promedio personal
promedios_materias = [0] * C # Lista para acumular sumas por materia
for i in range(F):
    print(f"{nombres[i]:<12}", end="") # Nombre alineado a la izquierda
    suma_alumno = 0
    for j in range(C):
        nota = calificaciones[i][j]
        print(f"{nota:12.2f}", end="") # Nota con 2 decimales
        suma_alumno += nota
        promedios_materias[j] += nota # Sumar para el promedio vertical
    promedio_final = suma_alumno / C
    print(f"{promedio_final:12.2f}") # Imprimir promedio de la fila
# 3. Imprimir fila final de promedios por materia
print(f"{'Promedio':<12}", end="")
for j in range(C):
    prom_materia = promedios_materias[j] / F
    print(f"{prom_materia:12.2f}", end="")
print() # Salto de línea final