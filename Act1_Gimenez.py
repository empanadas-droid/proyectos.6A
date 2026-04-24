class Alumno:
    def __init__(self):
        self.nombre = input("Ingrese nombre: ")
        self.nota = int(input("Ingrese nota: "))

    def aprobados(self):
        if self.nota >= 7:
            print("El alumno", self.nombre, "aprobó")
        else:
            print("El alumno", self.nombre, "no aprobó")


Alumno1 = Alumno()
Alumno1.aprobados()