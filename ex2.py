import random
import tkinter as tk
from tkinter import messagebox


jokes = []
current_setup = ""
current_punchline = ""

def loadJokes():
    global jokes
    try:
        file = open('random_jokes.txt', 'r')
        for line in file:
            line = line.strip()
            if '?' in line:
                parts = line.split('?', 1)
                setup = parts[0] + '?'
                punchline = parts[1]
                jokes.append([setup, punchline])
        file.close()
    except:
        messagebox.showerror("Error", "Cannot find randomJokes.txt file!")

def tellJoke():
    """Show a random joke setup."""
    global current_setup, current_punchline
    
    if len(jokes) == 0:
        joke_label.config(text="No jokes available!")
        return
    
    
    random_joke = random.choice(jokes)
    current_setup = random_joke[0]
    current_punchline = random_joke[1]
    
    
    joke_label.config(text=current_setup)
    punchline_button.config(state='normal')  

def showPunchline():
    """Show the punchline of the current joke."""
    joke_label.config(text=current_setup + "\n\n" + current_punchline)
    punchline_button.config(state='disabled') 


window = tk.Tk()
window.title("Alexa Joke Teller")
window.geometry("500x400")
window.config(bg='lightblue')

title_label = tk.Label(window, text="Alexa Joke Teller", 
                      font=("Arial", 20, "bold"), bg='lightblue')
title_label.pack(pady=20)

joke_label = tk.Label(window, text="Click 'Tell me a Joke' to start!", 
                     font=("Arial", 14), bg='white', 
                     width=40, height=10, wraplength=400)
joke_label.pack(pady=20)

joke_button = tk.Button(window, text="Tell me a Joke", 
                       font=("Arial", 12), bg='green', fg='white',
                       command=tellJoke, width=15)
joke_button.pack(pady=5)

punchline_button = tk.Button(window, text="Show Punchline", 
                            font=("Arial", 12), bg='orange', fg='white',
                            command=showPunchline, width=15, state='disabled')
punchline_button.pack(pady=5)

quit_button = tk.Button(window, text="Quit", 
                       font=("Arial", 12), bg='red', fg='white',
                       command=window.quit, width=15)
quit_button.pack(pady=5)

loadJokes()

if len(jokes) > 0:
    info_label = tk.Label(window, text=f"Loaded {len(jokes)} jokes!", 
                         font=("Arial", 10), bg='lightblue')
    info_label.pack(pady=10)

window.mainloop()