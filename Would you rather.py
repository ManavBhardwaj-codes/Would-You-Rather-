from tkinter import *
window=Tk()
window.state("zoomed")

class new_window:
    def __init__(self,red_text,blue_text):
        self.red_text=red_text
        self.blue_text=blue_text
    def create(self):
        global button1,button2
        button1=Button(window,height=15,width=1000,fg="white",bg="red",font=("Comic Sans MS",13,"bold italic"),text=self.red_text,command=next_question,activeforeground="white",activebackground="red")
        button1.pack(side="top")
        button2=Button(window,height=24,width=1000,fg="white",bg="blue",font=("Comic Sans MS",13,"bold italic"),text=self.blue_text,command=next_question,activeforeground="white",activebackground="blue")
        button2.pack(side="bottom")
        label=Label(window,text="Would you rather...",width=17,height=3,font=("Comic Sans MS",10,"bold italic"))
        label.place(x=790,y=20,anchor="center")

def next_question():
    if start_button.winfo_exists():
        for widget in window.winfo_children():
            widget.destroy()
        a.create()
    elif button2.cget("text")=="Pet unicorn":
        for widget in window.winfo_children():
            widget.destroy()
        b.create()
    elif button2.cget("text")=="No music":
        for widget in window.winfo_children():
            widget.destroy()
        c.create()
    elif button2.cget("text")=="Free food":
        for widget in window.winfo_children():
            widget.destroy()
        d.create()
    elif button2.cget("text")=="Ability to teleport":
        for widget in window.winfo_children():
            widget.destroy()
        label=Label(window,text="Thanks for Playing!",font=("Comic Sans MS",50,"bold italic"))
        label.pack(expand=True)
    
a=new_window("Pet dragon","Pet unicorn")
b=new_window("No phone","No music")
c=new_window("Free travel","Free food")
d=new_window("Ability to fly","Ability to teleport")
start_button=Button(window,width=50,height=50,bg="green",text="Start Game!",command=next_question,font=("Comic Sans MS",20,"bold italic"))
start_button.pack(expand=True)


window.mainloop()

        