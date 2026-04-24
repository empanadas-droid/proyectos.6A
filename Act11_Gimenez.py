import random

class Hechicero:
    def __init__(self,nombre):
        self.nombre=nombre
        self.vida=100
        self.energia=50

    def mostrar(self):
        print(self.nombre,"tiene",self.vida,"de vida y",self.energia,"de energía")

    def atacar(self,objetivo):
        daño=random.randint(10,20)
        objetivo.vida=objetivo.vida-daño
        print(self.nombre,"atacó y causó",daño,"de daño")

    def hechizo(self,objetivo):
        if self.energia>=10:
            daño=random.randint(20,35)
            self.energia=self.energia-10
            objetivo.vida=objetivo.vida-daño
            print(self.nombre,"lanzó un hechizo y causó",daño,"de daño")
        else:
            print("No tenés suficiente energía")

    def recargar(self):
        recarga=random.randint(10,20)
        self.energia=self.energia+recarga
        print(self.nombre,"recargó",recarga,"de energía")

    def vivo(self):
        return self.vida>0

nombre=input("Ingresa el nombre de tu hechicero: ")

jugador=Hechicero(nombre)
enemigo=Hechicero("Enemigo")

fin=0

while fin==0:

    print()
    print("Estado actual:")
    jugador.mostrar()
    enemigo.mostrar()

    print()
    print("1-Ataque normal")
    print("2-Hechizo (gasta energía)")
    print("3-Recargar energía")

    opcion=int(input("Elegí una acción: "))

    if opcion==1:
        jugador.atacar(enemigo)

    elif opcion==2:
        jugador.hechizo(enemigo)

    elif opcion==3:
        jugador.recargar()

    if enemigo.vivo():

        print()
        print("Turno del enemigo")

        accion=random.randint(1,3)

        if accion==1:
            enemigo.atacar(jugador)
        elif accion==2:
            enemigo.hechizo(jugador)
        else:
            enemigo.recargar()

    if jugador.vivo()==0:
        print()
        print("Perdiste el duelo")
        fin=1

    elif enemigo.vivo()==0:
        print()
        print("Ganaste el duelo")
        fin=1

print("GAME OVER")