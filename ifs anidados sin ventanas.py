#Programa con ifs anidados sin ventanas
inscrito="a"
cal=0
inscrito=str(input("Esta inscrito? (S/N): "))
if inscrito=="s" or inscrito=="S":
    cal=int(input("Calificacion: "))
    if cal>=6:
        print("Estas aprovado")
    else:
        print("Estas reprobado")