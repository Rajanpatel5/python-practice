import tkinter as tk
from tkinter import messagebox
import webbrowser

def login():
     username =username_entry.get()
     password = userpassword_entry.get()
     if username== "rajan" and password =="rajan@123":
          webbrowser.open("www.google.com")
     else:
          messagebox.showinfo("access denied","wrong usernam or password")



root = tk.Tk()

root.title("login application")

username_lebal = tk.Label(root,text="USERNAME")
username_lebal.grid(row=0,column=0)


userpassword_lebal = tk.Label(root,text="PASSWORD")
userpassword_lebal.grid(row=1,column=0)


username_entry =tk.Entry(root)
username_entry.grid(row=0,column=1)

userpassword_entry =tk.Entry(root)
userpassword_entry.grid(row=1,column=1)

button = tk.Button(root,text="login",background="red",command=login)
button.grid(row=3,column=1)




root.mainloop()
