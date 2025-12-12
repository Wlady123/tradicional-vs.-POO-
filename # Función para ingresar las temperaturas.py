# Función para ingresar las temperaturas
def ingresar_temperaturas():
    temperaturas = []                      # Lista vacía
    for i in range(7):                     # Repite 7 veces (7 días)
        temp = float(input("Ingrese la temperatura del día " + str(i+1) + ": "))
        temperaturas.append(temp)          # Guarda la temperatura
    return temperaturas                    # Devuelve la lista


# Función para calcular el promedio
def calcular_promedio(temperaturas):
    suma = 0                               # Variable para sumar
    for t in temperaturas:                # Recorre la lista
        suma = suma + t                   # Suma cada temperatura
    promedio = suma / 7                   # Divide para 7 días
    return promedio                       # Devuelve el promedio


# Programa principal
temperaturas = ingresar_temperaturas()    # Llamada a la función de entrada
promedio = calcular_promedio(temperaturas)# Llamada a la función de cálculo

print("Las temperaturas ingresadas son:", temperaturas)
print("El promedio semanal es:", promedio)
