import random

class Aventurero:
    def __init__(self,nombre):
        self.nombre=nombre
        self.inventario=[]

    def guardar(self,objeto):
        self.inventario.append(objeto)
        print("Guardaste:",objeto)

    def usar(self,objeto):
        print("Usaste:",objeto)

    def descartar(self,objeto):
        print("Descartaste:",objeto)

    def mostrar_inventario(self):
        print("Inventario:",self.inventario)

nombre=input("Ingresa el nombre del aventurero: ")

jugador=Aventurero(nombre)

objetos=["arco","pocion","linterna","violin","libro","lapiz","cd"]

seguir=1

while seguir==1:

    print()
    print("Explorando")

    objeto=random.choice(objetos)
    print("Encontraste:",objeto)

    opcion=0
    while opcion<1 or opcion>5:
        print()
        print("1-Guardar objeto")
        print("2-Usar objeto")
        print("3-Descartar objeto")
        print("4-Ver inventario")
        print("5-Salir")
        opcion=int(input("Elija una opción: "))
        if opcion<1 or opcion>5:
            print("Opción inválida")
    if opcion==1:
        jugador.guardar(objeto)
    elif opcion==2:
        jugador.usar(objeto)
    elif opcion==3:
        jugador.descartar(objeto)
    elif opcion==4:
        jugador.mostrar_inventario()
    elif opcion==5:
        seguir=0

print()
print("GAME OVER")