from tkinter import *
from tkinter import messagebox

window = Tk()


window.title("Virus Detection")

window.geometry("600x600")


def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found" )


btn = Button(window, text="Scan Me", command=msg)

btn.pack()


window.mainloop()

