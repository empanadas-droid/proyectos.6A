import random

class Torre:
    def __init__(self):
        self.vida=100

    def estado(self):
        print("La torre tiene",self.vida,"de vida")

    def recibir_daño(self):
        daño=random.randint(10,20)
        self.vida=self.vida-daño
        print("La torre recibe",daño,"de daño")

    def reparar(self):
        reparacion=random.randint(10,20)
        self.vida=self.vida+reparacion
        print("Reparaste",reparacion,"de vida")


torre=Torre()
ronda=1
while torre.vida>0 and ronda<=10:

    print()
    print("RONDA",ronda)
    print()
    print("Estado actual de la torre:")
    torre.estado()
    print()
    print("1-Reparar torre")
    print("2-No hacer nada")
    opcion=0
    while opcion!=1 and opcion!=2:
        opcion=int(input("Elija una acción: "))
        if opcion!=1 and opcion!=2:
            print("Opción inválida")

    if opcion==1:
        torre.reparar()

    elif opcion==2:
        print("No hiciste nada")
    print()
    print("Ataque enemigo")
    torre.recibir_daño()

    ronda=ronda+1

print()
print("Resultado final")
if torre.vida>0:
    print("La torre resistió los ataques")
else:
    print("La torre fue destruida")
print("GAME OVER")