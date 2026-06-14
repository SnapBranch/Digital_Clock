from tkinter import*
from time import *

def update():
    timestring = strftime('%I : %M : %S %p')
    timelabel.config(text = timestring)

    daystring = strftime('%A')
    daylabel.config(text = daystring)

    datestring = strftime('%d / %B / %Y')
    datelabel.config(text = datestring)

    win.after(1000, update)

win = Tk()
win.resizable(False, False)
win.title("Clock")
icon = PhotoImage(file='C:\\Users\\swraj\\OneDrive\\Desktop\\clock_pic.png')
win.iconphoto(True, icon)

timelabel = Label(win, font = ('arial', 50), fg = '#00FF00', bg = 'black')
timelabel.pack()

daylabel = Label(win, font = ('arial', 25), fg = '#00FF00', bg = 'black',)
daylabel.pack(fill = X)

datelabel = Label(win, font = ('arial', 30), fg = '#00FF00', bg = 'black')
datelabel.pack(fill = X)

update()

win.mainloop()