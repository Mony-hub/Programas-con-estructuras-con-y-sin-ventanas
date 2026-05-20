#Programa con do-while sin ventanas
num=1
intentos=0
while True: 
    num=int(input("Ingrese un numero: "))
    intentos=intentos+1
    if num==0:
        break

print("Tardó ",intentos," en ingresar el 0")