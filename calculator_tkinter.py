from tkinter import *       #importing tkinter module

#---GUI interaction---
window = Tk()
window.title("tkinterCalculator")
window.geometry('290x250')
window.configure(bg='Grey')

#---Adding inputs---
e = Entry(window, bg='#1C1C1C', fg='#FFFFFF', width = 46, borderwidth = 5)
e.place(x = 0, y = 0)

def click(num):         #click function for buttons
    result = e.get()
    e.delete(0,END)
    e.insert(0, str(result) + str(num))

#---Buttons---
b = Button(window, text = '7', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(7))
b.place(x = 8, y = 60)

b = Button(window, text = '8', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(8))
b.place(x = 78, y = 60)

b = Button(window, text = '9', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(9))
b.place(x = 148, y = 60)

b = Button(window, text = '4', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(4))
b.place(x = 8, y = 110)

b = Button(window, text = '5', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(5))
b.place(x = 78, y = 110)

b = Button(window, text = '6', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(6))
b.place(x = 148, y = 110)

b = Button(window, text = '1', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(1))
b.place(x = 8, y = 160)

b = Button(window, text = '2', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(2))
b.place(x = 78, y = 160)

b = Button(window, text = '3', fg='#FFFFFF', bg='#3A3A3A', width = 8, command=lambda:click(3))
b.place(x = 148, y = 160)

b = Button(window, text = '0', fg='#FFFFFF', bg='#3A3A3A', width = 8, command= lambda:click(0))
b.place(x = 78, y = 210)

#---Operators---
def clear():        #for clear
    e.delete(0, END)
b = Button(window, text = 'CE', fg='#FFFFFF', bg='#F44336', width = 8, command= clear)
b.place(x = 8, y = 210)

def equal():        #for total
    n2 = e.get()
    e.delete(0,END)
    if math == "addition":
        e.insert(0, i + int(n2))
    elif math == "substraction":
        e.insert(0, i - int(n2))
    elif math == "multiplication":
        e.insert(0, i * int(n2))
    elif math == "division":
        e.insert(0, i / int(n2))
b = Button(window, text = '=', fg='#FFFFFF', bg='#FF9800', width = 8, command= equal)
b.place(x = 148, y = 210)

def add():        #for addition
    n1 = e.get()
    global math
    math = "addition"
    global i
    i = int(n1)
    e.delete(0,END)
b = Button(window, text = '+', fg='#FFFFFF', bg='#FF9800', width = 8, command= add)
b.place(x = 218, y = 210)

def sub():        #for substraction
    n1 = e.get()
    global math
    math = "substraction"
    global i
    i = int(n1)
    e.delete(0,END)
b = Button(window, text = '-', fg='#FFFFFF', bg='#FF9800', width = 8, command= sub)
b.place(x = 218, y = 160)

def mult():        #for multiplication
    n1 = e.get()
    global math
    math = "multiplication"
    global i
    i = int(n1)
    e.delete(0,END)
b = Button(window, text = '*', fg='#FFFFFF', bg='#FF9800', width = 8, command= mult)
b.place(x = 218, y = 110)

def div():        #for division
    n1 = e.get()
    global math
    math = "division"
    global i
    i = int(n1)
    e.delete(0,END)
b = Button(window, text = '/', fg='#FFFFFF', bg='#FF9800', width = 8, command= div)
b.place(x = 218, y = 60)

mainloop()      #to run the window