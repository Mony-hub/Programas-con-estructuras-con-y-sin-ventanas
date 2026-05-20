#Programa con listas con ventanas
import tkinter as tk
helados=[]
def listaguardar():
    sabor=e.get()
    helados=[]
    helados.append(sabor)
    tk.Label(v, text=f"{helados[-1]}").pack()

v=tk.Tk()
v.title("LIST")
v. geometry("800x500")
v.configure(background="#C3F8C7")
l=tk.Label(v, text="Ingrese sabores de helado", font=("Gadugi", 12))
l.pack(padx=5,pady=5)
e=tk.Entry(v)
e.pack(padx=10,pady=10)   
b=tk.Button(v,
        text="Guardar",
        command=listaguardar
        )
b.pack()
v.mainloop()