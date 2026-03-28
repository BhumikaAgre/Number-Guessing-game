import tkinter as tk
import random

#creating number
secret_number=random.randint(1, 100)
attempts=0
max_attempt=7

#check number
def check_number():
    global attempts
    try:
        guess=int(entry.get())
    except:
        result_label.config(text="Enter valid number :")
        return 
    
    attempts+=1

    if guess==secret_number:
        result_label.config(text="Wohoooo Correct Guess :)")
    elif guess> secret_number:
        result_label.config(text="OHHHH too High number ")
    else:
        result_label.config(text="OHHHH too Low number ")

    attempts_label.config(text=f"Attempts left:{max_attempt - attempts}")

    if attempts==max_attempt and guess!=secret_number:
        result_label.config(text=f"Game Overrrrr!! Number was{secret_number}")

#Creating window
root=tk.Tk()
root.title("Number Guessing Game")
root.geometry("300x250")

#widgets
title_label=tk.Label(root,text="Guess the number:(1-100)")
title_label.pack()

entry=tk.Entry(root)
entry.pack()

button=tk.Button(root,text="Check",command=check_number)
button.pack()

result_label=tk.Label(root,text=" ")
result_label.pack()

attempts_label=tk.Label(root,text="Attempts Left: 7")
attempts_label.pack()
root.mainloop()

