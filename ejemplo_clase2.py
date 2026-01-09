#Ejemplo practico de matrices en Python
Matriz = [ 
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [10,11,12]]
F = len(Matriz)
C = len(Matriz[0])
print("Matriz normal:")
for i in range(F):#Longitud de renglones filas
    for j in range (C):#Longitud de columnas
        print(Matriz[i][j], end="\t ")
    print(" ")# Nueva línea de cada fila... 

# Transposición: recorremos las columnas primero
transpuesta = [[f[i] for f in Matriz] for i in range(len(Matriz[0]))]

F2 = len(transpuesta)
C2 = len(transpuesta[0])
print("Matriz transpuesta:")
for i in range(F2):#Longitud de renglones filas
    for j in range (C2):#Longitud de columnas
        print(transpuesta[i][j], end="\t ")
    print(" ")# Nueva línea de cada fila... 