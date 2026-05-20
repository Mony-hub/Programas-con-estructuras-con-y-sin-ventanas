#Programa if simple con ventanas
import tkinter as tk

def SiSimple():
    w =int (e.get())
    if w>=18:
        t.configure(text="Eres Mayor de Edad")


v=tk.Tk()
v.title("IF SIMPLE")
v. geometry("800x500")
v.configure(background="#C3F8E8")
l=tk.Label(v, text="Edad", font=("Gadugi", 12))
l.pack(padx=5,pady=5)
e=tk.Entry(v)
e.pack(padx=10,pady=10)
t=tk.Label(v, text=" ", font=("Gadugi", 12))
t.pack(padx=5,pady=5)
b=tk.Button(v,
            text="¿Mayor de edad?",
            command=SiSimple
)
b.pack()
v.mainloop()