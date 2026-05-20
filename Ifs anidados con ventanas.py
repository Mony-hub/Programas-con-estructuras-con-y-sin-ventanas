# Programa Ifs anidados con ventanas
import tkinter as tk
def SiAnidado():
    Inscrito=Inse.get()
    calificacion=int(cale.get())
    if Inscrito=="s" or Inscrito =="S":
        if calificacion>=6:
            t.configure(text="Aprobado")
        else:
            t.configure(text="Reprobado")
    else:
        tk.Label(v,text="No esta incrito no podemos sacar calificacion",font=("Gadugi", 12)).pack()
v=tk.Tk()
v.title("IF ANIDADOS")
v. geometry("800x500")
v.configure(background="#C3F8E8")

Ins=tk.Label(v, text="Inscrito(S/N)", font=("Gadugi", 12))
Ins.pack(padx=5,pady=5)
Inse=tk.Entry()
Inse.pack(padx=10,pady=10)
cal=tk.Label(v, text="Calificacion", font=("Gadugi", 12))
cal.pack(padx=5,pady=5)
cale=tk.Entry()
cale.pack(padx=10,pady=10)
t=tk.Label(v, text=" ", font=("Gadugi", 12))
t.pack()
b=tk.Button(v,
            text="Aprobado?",
            command=SiAnidado    )
b.pack()
v.mainloop()