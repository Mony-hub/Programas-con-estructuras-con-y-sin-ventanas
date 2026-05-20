#Programa con for con ventanas
import tkinter as tk
def Para():
    numero=int(e.get())
    for i in range (10):
        r = numero*(i+1)
        tk.Label(v,text=f"{numero} x {i+1} = {r}", font=("Gadugi", 12)).pack()

v=tk.Tk()
v.title("FOR")
v. geometry("800x500")
v.configure(background="#C3F8E8")
l=tk.Label(v, text="Numero", font=("Gadugi", 12))
l.pack(padx=5,pady=5)
e=tk.Entry(v)
e.pack(padx=10,pady=10)
   
b=tk.Button(v,
        text="Tabla",
        command=Para
    )
b.pack()
v.mainloop()