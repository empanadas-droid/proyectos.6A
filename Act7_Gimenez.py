class Cuenta:
    def __init__(self):
        self.titular=input("Ingrese el titular: ")
        self.cantidad=float(input("Ingrese la cantidad: "))

    def imprimir(self):
        print("Titular:", self.titular)
        print("Cantidad:", self.cantidad)

class CajaAhorro(Cuenta):
    def __init__(self):
        super().__init__()

    def mostrar(self):
        print()
        print("Caja de Ahorro")
        super().imprimir()

class PlazoFijo(Cuenta):
    def __init__(self):
        super().__init__()
        self.plazo=int(input("Ingrese los dias de plazo: "))
        self.interes=float(input("Ingrese el interés: "))

    def calcular_interes(self):
        return self.cantidad*self.interes/100

    def mostrar(self):
        print()
        print("Plazo Fijo")
        print("Titular:", self.titular)
        print("Cantidad:", self.cantidad)
        print("Plazo:", self.plazo)
        print("Interés:", self.interes, "%")
        print("Importe de interés:", self.calcular_interes())

print("Cargar Caja de Ahorro")
caja1=CajaAhorro()
caja1.mostrar()

print()
print("Cargar Plazo Fijo")
plazo1=PlazoFijo()
plazo1.mostrar()