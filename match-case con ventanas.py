#Programa con match-case con ventanas
import tkinter as tk
def Casos():
    dia=e.get()
    match dia:
        case "Lunes":
            t.configure(text="Inicio de semana")
        case "Martes":
            t.configure(text="Ya ha pasado un día")
        case "Miercoles":
            t.configure(text="Ombligo de semana")
        case "Jueves":
            t.configure(text="Dos días para el fin de semana")
        case "Viernes":
            t.configure(text="Aguanta un día mas")
        case "Sabado":
            t.configure(text="Primer día de fin de semana")
        case "Domingo":
            t.configure(text="Disfruta esta día")
        case _:
            t.configure(text="No válido")

v=tk.Tk()
v.title("MATCH-CASE")
v. geometry("800x500")
v.configure(background="#F8C3E8")
tk.Label(v, text="Ingrese con MAYUSCULAS").pack
l=tk.Label(v, text="Dia", font=("Arial", 12))
l.pack(padx=5,pady=5)
x=tk.Label(v,text="(Primera letra MAYUSCULA)")
x.pack()
e=tk.Entry()
e.pack(padx=10,pady=10)
t=tk.Label(v, text=" ", font=("Arial", 12))
t.pack(padx=5,pady=5)
b=tk.Button(v,
            text="Frase",
            command=Casos
)
b.pack()
v.mainloop()