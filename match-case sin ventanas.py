#Programa con match-case sin ventanas
dia="dia"
print("Inicia con mayusculas")
dia=str(input("Día: "))
match dia:
    case "Lunes":
        print("Inicio de semana")
    case "Martez":
        print("Ya ha pasado un día")
    case "Miercoles":
        print("Ombligo de semana")
    case "Jueves":
        print("Dos días para el fin de semana")
    case "Viernes":
        print("Aguanta un día mas")
    case "Sabado":
        print("Primer día de fin de semana")
    case "Domingo":
        print("Disfruta esta día")
    case _:
        print("No válido")