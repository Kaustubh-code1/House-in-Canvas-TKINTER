# HELLO
from tkinter import *

win =Tk()
win.geometry("600x500")
win.title("Ripoff MSL")


c = Canvas(win,bg = "#dacdd4")
c.place(x = 10, y = 10, height = 600, width = 500)

coorBody = 150,150 , 150,290 , 400,290 , 400,150
coorRoof = 100,150, 275,100 , 450,150
coorDoor = 260,225 , 260,290 , 290,290 , 290,225
coorWin1 = 250,175 , 250,200 , 300,200 , 300,175




pg1 = c.create_polygon(coorBody, fill = "White")
pg2 = c.create_polygon(coorRoof, fill = "green")
pg3 = c.create_polygon(coorDoor, fill = "brown")
pg4 = c.create_polygon(coorWin1, fill = "blue")

win.mainloop()