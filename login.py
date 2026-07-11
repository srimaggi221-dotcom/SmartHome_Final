from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title("Login")
root.geometry("375x666")
root.resizable(False, False)

# Background Image
img = Image.open("images/design 5.png")
photo = ImageTk.PhotoImage(img)

bg = Label(root, image=photo)
bg.place(x=0, y=0)

# Open Dashboard
def open_dashboard():
    root.destroy()
    import dashboard

# Invisible Login Button
Button(
    root,
    text="",
    bd=0,
    highlightthickness=0,
    bg="white",
    activebackground="white",
    command=open_dashboard
).place(x=60, y=560, width=255, height=45)

root.mainloop()