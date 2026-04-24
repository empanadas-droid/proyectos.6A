import random

class Personaje:
    def __init__(self,nombre,vida,ataque):
        self.nombre=nombre
        self.vida=vida
        self.ataque=ataque
        self.defensa=0

    def estado(self):
        print(self.nombre,"tiene:",self.vida,"de vida")

    def atacar(self,objetivo):
        daño=self.ataque-objetivo.defensa

        if daño<0:
            daño=0

        objetivo.vida=objetivo.vida-daño
        objetivo.defensa=0

        print(self.nombre,"ataca a",objetivo.nombre,", causando",daño,"de daño")

    def defender(self):
        self.defensa=5
        print(self.nombre,"se defiende")

    def esta_vivo(self):
        return self.vida>0

class Jugador(Personaje):
    def elegir_accion(self):
        opcion=0
        while opcion!=1 and opcion!=2:
            print()
            print("1. Atacar")
            print("2. Defender")
            opcion=int(input("Elija una acción: "))

            if opcion!=1 and opcion!=2:
                print("Opción inválida")
        return opcion

class Enemigo(Personaje):
    def decidir_accion(self):
        return random.randint(1,2)


nombre=input("Ingrese el nombre de su personaje: ")

jugador=Jugador(nombre,100,20)
enemigo=Enemigo("Enemigo",100,15)

while jugador.esta_vivo() and enemigo.esta_vivo():

    print()
    print("Estado actual:")
    jugador.estado()
    enemigo.estado()

    accion=jugador.elegir_accion()

    if accion==1:
        jugador.atacar(enemigo)
    elif accion==2:
        jugador.defender()

    if enemigo.esta_vivo():
        print()
        print("Turno del enemigo")

        accion_enemigo=enemigo.decidir_accion()

        if accion_enemigo==1:
            enemigo.atacar(jugador)
        else:
            enemigo.defender()

print()
print("Resultado final: ")

if jugador.esta_vivo():
    print("Ganaste el combate")
else:
    print("Perdiste el combate")

print("GAME OVER")