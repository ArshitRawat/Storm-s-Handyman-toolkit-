from tkinter import *
import webbrowser
import autocraft 
from PIL import Image, ImageTk 
import autorefine
import autocliker
import sys
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


root = Tk()
root.title("Storm's Handyman Toolkit")
root.geometry("500x250")

# LEFT PANEL (IMAGE)
leftFrame = Frame(root, width=250, bg="white")
leftFrame.pack(side="left", fill="y")
img = Image.open(resource_path("leftpanel2.png"))
img = img.resize((150, 250))  
photo = ImageTk.PhotoImage(img)

img_label = Label(leftFrame, image=photo, bg="white")
img_label.image = photo
img_label.pack(expand=True, fill="both")

# RIGHT PANEL
rightFrame = Frame(root, bg="white", bd = 0)
rightFrame.pack(side="right", fill="both", expand=True)


def crafting():
    autocraft.running = True
    autocraft.craft()

def refining():
    autorefine.running = True
    autorefine.refines()

def clicking():
    autocliker.running = True
    autocliker.clicker()
    

row1 = Frame(rightFrame, bg="white")
row1.pack(anchor="w", pady=5) 
craftbtn = Button(row1, text="AUTO CRAFT BWING", command=crafting, width=25, bg = "white")
craftbtn.pack(side="left", padx=5)
craftLink = Label(row1, text="tutorial", fg="blue", cursor="hand2", bg = "white")
craftLink.pack(side="left", padx=5) 
craftLink.bind("<Button-1>", lambda e: webbrowser.open("https://example.com"))


row2 = Frame(rightFrame, bg="white")
row2.pack(anchor="w", pady=5) 
refinebtn = Button(row2, text="AUTO REFINE", command=refining, width=26, bg="white")
refinebtn.pack(side="left", pady=5)   
refineLink = Label(row2, text="tutorial", fg="blue", cursor="hand2", bg = "white")
refineLink.pack(side="left", padx=5) 
refineLink.bind("<Button-1>", lambda e: webbrowser.open("https://example.com"))


row3 = Frame(rightFrame, bg="white")
row3.pack(anchor="w", pady=5) 
clickerbtn = Button(row3, text="AUTO FARM CYC", command=clicking, width=26, bg="white")
clickerbtn.pack(side="left", pady=5)   
clickerLink = Label(row3, text="tutorial", fg="blue", cursor="hand2", bg = "white")
clickerLink.pack(side="left", padx=5) 
clickerLink.bind("<Button-1>", lambda e: webbrowser.open("https://example.com"))

row3 = Frame(rightFrame, bg="white")
row3.pack(anchor="w", pady=5) 
giftbtn = Button(row3, text="AUTO GIFT", width=26, bg="white")
giftbtn.pack(side="left", pady=5)   
giftLink = Label(row3, text="tutorial", fg="blue", cursor="hand2", bg = "white")
giftLink.pack(side="left", padx=5) 
giftLink.bind("<Button-1>", lambda e: webbrowser.open("https://example.com"))

row4 = Frame(rightFrame, bg="white")
row4.pack(anchor="w", pady=5)

text = Label(row4, text="Contact @ORIGINALS for support", bg="white", fg="black")
text.pack(side="left", padx=5)
root.mainloop()