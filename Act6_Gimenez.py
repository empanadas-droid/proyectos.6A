class Cliente:
    def __init__(self, nombre, cantidad):
        self.nombre=nombre
        self.cantidad=cantidad

    def depositar(self, monto):
        self.cantidad+=monto

    def extraer(self, monto):
        self.cantidad-=monto

    def mostrar_total(self):
        print(self.nombre, "tiene", self.cantidad)


class Banco:
    def __init__(self):
        print("Ingrese datos de los clientes")

        nombre1=input("Nombre del primer cliente: ")
        dinero1=int(input("Dinero inicial: "))

        nombre2=input("Nombre del segundo cliente: ")
        dinero2 = int(input("Dinero inicial: "))

        nombre3=input("Nombre del tercer cliente: ")
        dinero3=int(input("Dinero inicial: "))

        self.c1=Cliente(nombre1, dinero1)
        self.c2=Cliente(nombre2, dinero2)
        self.c3=Cliente(nombre3, dinero3)

    def operar(self):
        print("\nOperaciones")
        self.c1.depositar(100)
        self.c2.extraer(50)

    def deposito_total(self):
        total=self.c1.cantidad+self.c2.cantidad+self.c3.cantidad
        print("Total en el banco:", total)


b=Banco()
b.operar()

b.c1.mostrar_total()
b.c2.mostrar_total()
b.c3.mostrar_total()

b.deposito_total()