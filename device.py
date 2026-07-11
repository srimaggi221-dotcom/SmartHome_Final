from tkinter import *

def open_profile():
    root.destroy()
    import profile

root = Tk()
root.title("Device")
root.geometry("375x666")
root.resizable(False, False)

Label(root, text="DEVICE PAGE", font=("Arial",20,"bold")).pack(pady=100)

Button(root,
       text="Profile",
       font=("Arial",16),
       command=open_profile).pack()

root.mainloop()