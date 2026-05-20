#Programa con while con ventanas
import tkinter as tk
def Mientras(x,y):
    contraseña="1234"
    dato=x
    while dato!=contraseña:
        y.configure(text="INCORRECTO")
    y.configure(text="CORRECTO")



def main():
    v=tk.Tk()
    v.title("WHILE")
    v. geometry("800x500")
    v.configure(background="#F8C3E8")
    tk.Label(v, text="Ingrese con MAYUSCULAS").pack
    l=tk.Label(v, text="Contraseña", font=("Arial", 12))
    l.pack(padx=5,pady=5)
    e=tk.Entry()
    e.pack(padx=10,pady=10)
    t=tk.Label(v, text=" ", font=("Arial", 12))
    t.pack(padx=5,pady=5)
    b=tk.Button(v,
                text="¿Mayor de edad?",
                command=Mientras(e,t)
    )
    b.pack()
    v.mainloop()