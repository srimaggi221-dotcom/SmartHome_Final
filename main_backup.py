from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.title("Smart Home")
root.geometry("375x666")
root.resizable(False, False)

current = 1

label = Label(root)
label.place(x=0, y=0)

photo = None
flow = [
    "design 1.png",
    "design 2.png",
    "design 3.png",
    "design 4.png",
    "design 5.png",
    "design 6.png",
    "design 7.png",
    "design 8.png",
    "design 9.png",
    "design 10.png",
    "design 11.png",
    "design 12.png",

    "iPhone 13 mini - 5.png",
    "iPhone 13 mini - 6.png",
    "iPhone 13 mini - 7.png",
    "iPhone 13 mini - 8.png",
    "iPhone 13 mini - 9.png",
    "iPhone 13 mini - 10.png",
    "iPhone 13 mini - 11.png",
    "iPhone 13 mini - 12.png",
    "iPhone 13 mini - 13.png",
    "iPhone 13 mini - 15.png",
    "iPhone 13 mini - 16.png",
    "iPhone 13 mini - 17.png",
    "iPhone 13 mini - 18.png",
    "iPhone 13 mini - 21.png",
    "iPhone 13 mini - 22.png",
    "iPhone 13 mini - 23.png",
    "iPhone 13 mini - 31.png",
    "iPhone 13 mini - 75.png",
    "iPhone 13 mini - 76.png",
    "iPhone 13 mini - 77.png",
    "iPhone 13 mini - 78.png",
    "iPhone 13 mini - 79.png",
    "iPhone 13 mini - 80.png",
    "iPhone 13 mini - 86.png",
    "iPhone 13 mini - 87.png",
    "iPhone 13 mini - 89.png",
    "iPhone 13 mini - 90.png",
    "iPhone 13 mini - 92.png",
    "iPhone 13 mini - 93.png",
    "iPhone 13 mini - 94.png",
    "iPhone 13 mini - 105.png",
    "iPhone 13 mini - 106.png",
    "iPhone 13 mini - 108.png",
]

def show_screen(no):
    global photo

    if no <= 12:
        filename = f"images/design {no}.png"

    else:
        iphone_no = no - 8
        filename = f"images/iPhone 13 mini - {iphone_no}.png"

    img = Image.open(filename)
    img = img.resize((375, 666))

    photo = ImageTk.PhotoImage(img)
    label.config(image=photo)

def next_screen(event):
    global current

    if current < 116:
        current += 1
        show_screen(current)

show_screen(1)

label.bind("<Button-1>", next_screen)

root.mainloop()