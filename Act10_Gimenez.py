import random

class Auto:
    def __init__(self,nombre):
        self.nombre=nombre
        self.posicion=0

    def avanzar(self,distancia):
        self.posicion=self.posicion+distancia

    def mostrar(self):
        print(self.nombre,"está en la posición",self.posicion)

nombre=input("Ingresa el nombre de tu auto: ")

jugador=Auto(nombre)
enemigo1=Auto("Auto 1")
enemigo2=Auto("Auto 2")

meta=100
ganador=0

while ganador==0:

    print()
    print("Estado de la carrera:")
    jugador.mostrar()
    enemigo1.mostrar()
    enemigo2.mostrar()

    print()
    print("1-Acelerar fuerte")
    print("2-Acelerar suave")

    opcion=int(input("Elegí una acción: "))

    if opcion==1:
        avance=random.randint(15,25)
        jugador.avanzar(avance)
        print("Avanzaste",avance)

    elif opcion==2:
        avance=random.randint(5,15)
        jugador.avanzar(avance)
        print("Avanzaste",avance)


    # ENEMIGOS
    avance1=random.randint(10,20)
    enemigo1.avanzar(avance1)

    avance2=random.randint(10,20)
    enemigo2.avanzar(avance2)

    print("Los otros autos avanzan")

    if jugador.posicion>=meta:
        ganador=1
        print()
        print("Ganaste la carrera")

    elif enemigo1.posicion>=meta:
        ganador=1
        print()
        print("Perdiste, ganó el Auto 1")

    elif enemigo2.posicion>=meta:
        ganador=1
        print()
        print("Perdiste, ganó el Auto 2")

print("GAME OVER")