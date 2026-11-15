from tkinter import *
root=Tk()
root.geometry("500x400")

def show_message():
    label.config(text="Button Clicked!")
button=Button(root,text="Click me",command=show_message)
button.pack()
label=Label(root,text="")
label.pack()
root.mainloop()