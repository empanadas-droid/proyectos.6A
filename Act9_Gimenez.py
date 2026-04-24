import random

class Cofre:
    def __init__(self):
        self.abierto=0
        self.monedas=random.randint(10,50)

    def abrir(self):
        if self.abierto==0:
            self.abierto=1
            print("Abriste el cofre")
        else:
            print("Ya abrsite ese cofre")

    def mostrar_estado(self):
        if self.abierto==1:
            print("Cofre abierto con",self.monedas,"monedas")
        else:
            print("Cofre cerrado")


class Explorador:
    def __init__(self,nombre):
        self.nombre=nombre
        self.monedas=0

    def recolectar(self,cofre):
        if cofre.abierto==1 and cofre.monedas>0:
            self.monedas=self.monedas+cofre.monedas
            print("Recolectaste",cofre.monedas,"monedas")
            cofre.monedas=0
        else:
            print("No hay monedas para recolectar")

    def mostrar_estado(self):
        print("Explorador:",self.nombre,"- Monedas:",self.monedas)

nombre=input("Ingrese el nombre del explorador: ")
jugador=Explorador(nombre)

seguir=1

while seguir==1:

    print()
    print("Explorando")
    cofre=Cofre()

    usando_cofre=1

    while usando_cofre==1:

        print()
        cofre.mostrar_estado()

        print()
        print("1. Abrir cofre")
        print("2. Recolectar monedas")
        print("3. Continuar explorando")
        print("4. Salir")

        opcion=int(input("Elija una opción: "))

        if opcion==1:
            cofre.abrir()

        elif opcion==2:
            jugador.recolectar(cofre)

        elif opcion==3:
            usando_cofre=0

        elif opcion==4:
            usando_cofre=0
            seguir=0

        print()
        jugador.mostrar_estado()

print()
print("Fin de la exploración")
print("Monedas totales:",jugador.monedas)
print("GAME OVER")