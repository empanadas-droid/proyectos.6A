class Agenda:
    def __init__(self):
        self.contactos=[]

    def agregar(self):
        nombre=input("Nombre: ")
        tele=input("Teléfono: ")
        mail=input("Email: ")
        self.contactos.append([nombre, tele, mail])

    def mostrar(self):
        for contacto in self.contactos:
            print(contacto)

    def buscar(self):
        nombre=input("Buscar nombre: ")
        for contacto in self.contactos:
            if contacto[0] == nombre:
                print(contacto)

    def editar(self):
        nombre=input("Nombre a editar: ")
        for contacto in self.contactos:
            if contacto[0] == nombre:
                contacto[1] = input("Nuevo teléfono: ")
                contacto[2] = input("Nuevo email: ")

agenda=Agenda()
op = "0" 
while op != "5":
    print("1-Agregar")
    print("2-Mostrar")
    print("3-Buscar")
    print("4-Editar")
    print("5-Salir")

    op = input("Opción: ")

    if op == "1":
        agenda.agregar()
    elif op == "2":
        agenda.mostrar()
    elif op == "3":
        agenda.buscar()
    elif op == "4":
        agenda.editar()