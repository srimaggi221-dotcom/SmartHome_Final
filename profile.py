from tkinter import *

def open_settings():
    root.destroy()
    import settings

root = Tk()
root.title("Profile")
root.geometry("375x666")
root.resizable(False, False)

Label(root, text="PROFILE PAGE", font=("Arial",20,"bold")).pack(pady=100)

Button(root,
       text="Settings",
       font=("Arial",16),
       command=open_settings).pack()

root.mainloop()