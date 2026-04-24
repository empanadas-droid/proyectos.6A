class Calculadora:
     def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

     def suma(self):
        return self.num1 + self.num2

     def resta(self):
        return self.num1 - self.num2

     def multiplicacion(self):
         return self.num1 * num2

     def division(self):
         return self.num1 / self.num2

     def resultados(self):
      print("La suma de los dos numeros es:", self.suma())
      print("La resta de los numeros es:", self.resta())
      print("La multiplicacion de los numeros es:", self.multiplicacion())
      print("La division de los numeros es:", self.division())

num1=int(input("Ingrese el primer numero: "))
num2=int(input("Ingrese el segundo numero: "))

calc=Calculadora(num1, num2)
calc.resultados()