#Programa con diccionarios con ventanas
import tkinter as tk
perro={
    "Raza: ": "Dalmata",
    "Nombre: " : "Manchas",
    "Edad: ": 3,
    "Color: ":"Blanco con Negro"
    }
def diccionario():
    for x,y in perro.items():
        tk.Label(v,text=f"{x,y}",font=("Gadugi", 12)).pack()

v=tk.Tk()
v.title("DICCTIONARY")
v. geometry("800x500")
v.configure(background="#C3F8C7")
l=tk.Label(v, text="Datos del perro de mi vecino", font=("Gadugi", 12))
l.pack(padx=5,pady=5)  
b=tk.Button(v,
        text="Mostrar",
        command=diccionario
        )
b.pack()
v.mainloop()