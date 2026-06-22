class Calculator:

    def divide(self,a,b):
        try:
            result = a/b
            print("Result:",result)
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed!")

    def add(self,a,b):
        print("Sum:",a+b)

    def subtract(self,a,b):
        print("Difference:",a-b)

    def multiply(self,a,b):
        print("Product:",a*b)


calc=Calculator()

calc.add(10,5)
calc.subtract(10,5)
calc.multiply(10,5)
calc.divide(10,0)