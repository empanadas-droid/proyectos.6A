class Triangulo:
    def __init__(self, lado1, lado2, lado3):
        self.lado1=lado1
        self.lado2=lado2
        self.lado3=lado3
    
    def mayor(self):
        mayor=self.lado1
        if self.lado2>mayor:
            mayor=self.lado2
        if self.lado3>mayor:
            return mayor

    def tipo(self):
        if self.lado1 == self.lado2 and self.lado1 == self.lado3:
            return"Equilatero"
        elif self.lado1 == self.lado2 or self.lado1 == self.lado3 or self.lado2 == self.lado3:
            return"Isosceles"
        else:
            return"Escaleno"

    def cual(self):
        print("Lado mayor:", self.mayor())
        print("Tipo:", self.tipo())

lado1=int(input("Ingrese lado 1: "))
lado2=int(input("Ingrese lado 2: "))
lado3=int(input("Ingrese lado 3: "))

triangulo=Triangulo(lado1, lado2, lado3)
triangulo.cual()
