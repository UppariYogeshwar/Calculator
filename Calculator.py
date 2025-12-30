import tkinter as tk
'''Imports TKinter module
tk is an alias for easy access'''
def press(v):
    entry.insert(tk.END,v)
'''called when a number or operator button is clicked
Inserts the pressed value at the end of ENTRY widger'''
def clear():
    entry.delete(0,tk.END)
'''Clears the calculator screen
Deletes all characters from index 0 to end'''
#calculation function
def calc():
    try:
        result=eval(entry.get())
        '''entry.get() retrives the expression (e.g. 5+3)
        eval() evaluates the string as a Python expression'''
        entry.delete(0,tk.END)
        '''clears the old expession'''
        entry.insert(0,result)
        '''displays the result of expresssion'''
    except:
        entry.delete(0,tk.END)
        entry.insert(0,"Cannot divide by zero(invalid exp)")
        '''Handles invalid expressions (e.g. 5++)
        Displays ërrors instead of crashing'''
#Main window creation
root=tk.Tk()
'''creates the main appliication'''
root.title("Calculator")
'''sets the background color(dark theme)'''
root.configure(bg="#1e1e1e")
'''sets the background color(dark theme)'''
root.resizable(False, False)
#entry widgets
entry=tk.Entry(
    root,
    font=("Times new Roman",20),
    bg="#2d2d2d",
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)
'''place entry at top
column span =4 makes it streach across 4 columns'''
#button labels
buttons=[
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]
'''represent calaclator buttons stored in'''
#dynamic button creation
r=1
c=0
'''Rows and column counters for grid layout'''
for b in buttons:
    cmd=calc if b== "=" else lambda x=b: press(x)
    '''if button is "=", cal calc()
    otherwise call press() with the button value 
    lambda x=b prevents late binfing issue'''
    tk.Button(
        root,
        text=b,
        command=cmd,
        font=("Calibri",14),
        width=5,
        height=2,
        bg="#ff9500" if b in "+-*/" else "#3a3a3a",
        #operator buttons are orange ,number buttons are grey
        fg="white",
        bd=0,

    ).grid(row=r,column=c,padx=6,pady=6)
    c+=1
    #after 4 columns move to next row
    if c==4:
        r+=1
        c=0
#moves to next row after 4 buttons
tk.Button(
root,
text="C",
command=clear,
font=("Calibri",14),
bg="#f3bf3b"  if b in "+-*/" else "#3a3a3a",
fg="white",
bd=0,
width=22,
height=2

).grid(row=r,column=c,columnspan=4,pady=8)

'''clear the calculator'''
root.mainloop()
