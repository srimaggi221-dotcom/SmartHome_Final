from tkinter import *

def open_device():
    root.destroy()
    import device

root = Tk()
root.title("Dashboard")
root.geometry("375x666")
root.resizable(False, False)

Label(root, text="DASHBOARD", font=("Arial",20,"bold")).pack(pady=100)

Button(root,
       text="Device Page",
       font=("Arial",16),
       command=open_device).pack()

root.mainloop()