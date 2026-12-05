import tkinter
# create window
win=tkinter.Tk()

#title
win.title("first")
#geomtery
win.geometry("300x400")
#fixed size
win.resizable(width=False,height=False)
#color
mycolor='#000fff000'
win.configure(bg=mycolor)
'''
#background image

background_img=tkinter.PhotoImage(file="background.png")
background_label=tkinter.Label(win,image=background_img)
background_label.image=background_img
background_label.grid(row=0,column=0)
'''
#create label
#mylabel=tkinter.Label(win,text="hello",fg="red",bg="yellow",width=10,height=2)
#mylabel.pack(side=LEFT)

win.mainloop()