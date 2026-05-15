# regustro de horas trabajadas 
# crea una matriz con 4 recursos (nombre y horas de lunes a viernes).
# crea una funcion para calcular lasuma total de horas por recurso.
# clasificar como "sobre tiempo" si es mayor a 40 horas, de lo contrario "horario estandar"
# imprimir nombre, total de horas y clasificacion.
# Crear la matriz de horas trabajadas
recursos = [
    ["Juan", 8, 8, 8, 8, 8],    
    ["Maria", 9, 9, 9, 9, 9],    
    ["Carlos", 7, 7, 7, 7, 7],    
    ["Ana", 10, 10, 10, 10, 10]
]                                       
# Función para calcular la suma total de horas por recurso
def calcular_horas_totales(recurso):
    nombre = recurso[0]
    horas = recurso[1:]
    total_horas = sum(horas)
    return nombre, total_horas      
                                                    
# Clasificar y mostrar resultados
for recurso in recursos:
    nombre, total_horas = calcular_horas_totales(recurso)
    if total_horas > 40:
        clasificacion = "sobre tiempo"
    else:
        clasificacion = "horario estandar"
    print(f"{nombre}: Total de horas = {total_horas}, Clasificación = {clasificacion}")                     
    