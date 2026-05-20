#Programa con listas sin ventanas

helados=[]
sabor=""
print("Ingrese 5 sabores de helado de su gusto:")
for i in range(5):
    sabor=str(input("-->"))
    helados.append(sabor)

print("Los sabores que ingresó son: ")
for i in range(5):
    print(helados[i])