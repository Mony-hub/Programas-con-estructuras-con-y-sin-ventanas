#Programa If-Else con ventanas
import tkinter as tk
def SiSino():
    w=int(e.get())
    if w>=18:
        t.configure(text="Eres Mayor de Edad")
    else:
        t.configure(text="Eres Menor de Edad")

v=tk.Tk()
v.title("IF ElSE")
v. geometry("800x500")
v.configure(background="#F8C3E8")

l=tk.Label(v, text="Edad", font=("Arial", 12))
l.pack(padx=5,pady=5)
e=tk.Entry(v)
e.pack(padx=10,pady=10)

t=tk.Label(v, text=" ", font=("Arial", 12))
t.pack(padx=5,pady=5)
b=tk.Button(v,
            text="¿Mayor de edad?",
            command=SiSino
)
b.pack()
v.mainloop()