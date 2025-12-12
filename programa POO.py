# Clase base que representa el clima de un día
class ClimaDiario:

    def __init__(self):
        self.temperatura = 0.0   # Atributo encapsulado (dato del día)

    def ingresar_temperatura(self):
        self.temperatura = float(input("Ingrese la temperatura del día: "))

    def obtener_temperatura(self):
        return self.temperatura


# Clase hija que representa el clima semanal
class ClimaSemanal(ClimaDiario):

    def __init__(self):
        self.temperaturas = []   # Lista para guardar las temperaturas

    def ingresar_temperaturas(self):
        for i in range(7):
            print("Día", i + 1)
            self.ingresar_temperatura()            # Uso de método heredado
            self.temperaturas.append(self.temperatura)

    def calcular_promedio(self):
        suma = 0
        for t in self.temperaturas:
            suma = suma + t
        promedio = suma / 7
        return promedio


# Programa principal
clima = ClimaSemanal()              # Crear objeto
clima.ingresar_temperaturas()       # Ingresar datos
promedio = clima.calcular_promedio()# Calcular promedio

print("Temperaturas registradas:", clima.temperaturas)
print("Promedio semanal:", promedio)
