class Persona:
    def __init__(self):
        self.nombre = input("Ingrese el nombre: ")
        self.edad = int(input("Ingrese la edad: "))

    def mayores(self):
        if self.edad >= 18:
            print("La persona", self.nombre, "es mayor de edad")
        else:
            print("La persona", self.nombre, "no es mayor de edad")

Persona1 = Persona()
Persona1.mayores()