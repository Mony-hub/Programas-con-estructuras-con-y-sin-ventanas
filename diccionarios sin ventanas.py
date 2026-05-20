#Programa con diccionarios sin ventanas
perro={
    "Raza: ": "Dalmata",
    "Nombre: " : "Manchas",
    "Edad: ": 3,
    "Color: ":"Blanco con Negro"
}
print("Datos del perro del vecino")
for x,y in perro.items():
    print(x,y)