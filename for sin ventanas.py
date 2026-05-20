#Programa con for sin ventanas
numero=0
numero = int(input("Ingrese un numero: "))
for i in range (10):
    r = numero*(i+1)
    print(numero, "x", i+1, "=", r)