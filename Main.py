import tkinter 
from PIL import Image,ImageTk
import random
Arnab = tkinter.Tk()
Arnab.attributes('-fullscreen',True)
Arnab.attributes('-topmost',True)
Arnab.attributes('-transparentcolor','black')
width = Arnab.winfo_screenwidth()
height = Arnab.winfo_screenheight()
canvas = tkinter.Canvas(Arnab,width=width,height=height,bg='black',highlightthickness=0)
canvas.pack()
img = Image.open("C:\\Users\\user\\OneDrive\\Desktop\\Spider Prank\\PP.png")

Arnab_img =ImageTk.PhotoImage(img)

def add_arnab():
    x = random.randint(0, width)
    y = random.randint(0, height)
    canvas.create_image(x,y,image = Arnab_img)
    Arnab.after(500, add_arnab)
Arnab.protocol('WM_DELETE_WINDOW',lambda:None)
add_arnab()
Arnab.mainloop()