# Google Translate using python with GUI

from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES

def change(text="type", src="English", dest="Hindi"):
    text1=text
    src1=src
    dest1=dest
    trans = Translator()
    trans1 = trans.tranlate(text, src=src1, dest=dest1)
    return trans1

root = Tk()
root.title("Google Translate GUI")
root.geometry("400x300")
root.config(bg="lightblue")

lab_txt=Label(root,text="Enter text to translate:", bg="lightblue", font=("Arial", 12))
lab_txt.place(x=20, y=20, height=30, width=200)

frame = Frame(root).pack(side=BOTTOM)

Sor_txt = Text(frame, font=("Arial", 12), wrap=WORD, height=5, width=40)
Sor_txt.place(x=20, y=60, height=100, width=360)

list_text = list(LANGUAGES.values())

comb_sor = ttk.Combobox(frame,value=list_text)
comb_sor.place(x=20, y=170, height=30, width=100)
comb_sor.set("english")

button_change = Button(frame, text="Change Language", font=("Arial", 10), bg="lightgreen")
button_change.place(x=140, y=170, height=30, width=120)

comb_dest = ttk.Combobox(frame, value=list_text)
comb_dest.place(x=280, y=170, height=30, width=100)
comb_dest.set("english")

dest_txt = Text(frame, font=("Arial", 12), wrap=WORD, height=5, width=40)
dest_txt.place(x=20, y=210, height=100, width=360)


root.mainloop()