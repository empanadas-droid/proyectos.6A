import random

class Jugador:
    def __init__(self,nombre):
        self.nombre=nombre
        self.puntos=0

    def lanzar_dado(self):
        dado=random.randint(1,6)
        print(self.nombre,"sacó",dado)
        self.puntos=self.puntos+dado

    def estado(self):
        print(self.nombre,"tiene",self.puntos,"puntos")

nombre=input("Ingresa el nombre del jugador: ")

jugador=Jugador(nombre)
enemigo1=Jugador("Jugador 2")
enemigo2=Jugador("Jugador 3")

ronda=1

while ronda<=5:

    print()
    print("Número de ronda:",ronda)

    print()
    print("1-Lanzar dado")

    opcion=0
    while opcion!=1:
        opcion=int(input("Elegí una acción: "))
        if opcion!=1:
            print("Opción inválida")

    jugador.lanzar_dado()
    enemigo1.lanzar_dado()
    enemigo2.lanzar_dado()

    print()
    print("Estado de la ronda:")
    jugador.estado()
    enemigo1.estado()
    enemigo2.estado()

    ronda=ronda+1
print()
print("RESULTADO FINAL")

if jugador.puntos>enemigo1.puntos and jugador.puntos>enemigo2.puntos:
    print("Ganaste el juego")
elif enemigo1.puntos>jugador.puntos and enemigo1.puntos>enemigo2.puntos:
    print("Ganó el Jugador 2")
elif enemigo2.puntos>jugador.puntos and enemigo2.puntos>enemigo1.puntos:
    print("Ganó el Jugador 3")
else:
    print("Empate")

print("GAME OVER")