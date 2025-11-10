import random
import tkinter as tk
from tkinter import messagebox

# Variables to store quiz data
difficulty = 0
score = 0
question_number = 0
tries = 1
number1 = 0
number2 = 0
sign = ''
answer = 0

def displayMenu():
    """Show difficulty menu."""
    menu_screen.pack(fill='both', expand=True)
    quiz_screen.pack_forget()
    result_screen.pack_forget()

def randomInt(level):
    """Make random number based on level."""
    if level == 1:  # Easy
        return random.randint(0, 9)
    elif level == 2:  # Moderate
        return random.randint(10, 99)
    else:  # Advanced
        return random.randint(1000, 9999)

def decideOperation():
    """Pick + or - randomly."""
    return random.choice(['+', '-'])

def startGame(level):
    """Start quiz at chosen level."""
    global difficulty, score, question_number
    difficulty = level
    score = 0
    question_number = 0
    showNextQuestion()

def showNextQuestion():
    """Show a new question."""
    global question_number, tries, number1, number2, sign, answer
    
    if question_number >= 10:
        displayResults()
        return
    
    question_number = question_number + 1
    tries = 1
    number1 = randomInt(difficulty)
    number2 = randomInt(difficulty)
    sign = decideOperation()
    
    if sign == '+':
        answer = number1 + number2
    else:
        answer = number1 - number2
    
    question_text.config(text=f"Question {question_number}/10")
    score_text.config(text=f"Score: {score}/100")
    problem_text.config(text=f"{number1} {sign} {number2} =")
    answer_box.delete(0, tk.END)
    message_text.config(text="")
    
    menu_screen.pack_forget()
    result_screen.pack_forget()
    quiz_screen.pack(fill='both', expand=True)
    answer_box.focus()
    submit_btn.config(state='normal')
    next_btn.config(state='disabled')

def submitAnswer():
    """Check the answer."""
    global score, tries
    
    try:
        user_answer = int(answer_box.get())
    except:
        messagebox.showerror("Error", "Please type a number!")
        return
    
    correct, points = isCorrect(user_answer, answer, tries)
    
    if correct:
        score = score + points
        message_text.config(text=f"Correct! +{points} points", fg='green')
        submit_btn.config(state='disabled')
        next_btn.config(state='normal')
    else:
        if tries == 1:
            tries = 2
            message_text.config(text="Wrong! Try again.", fg='red')
            answer_box.delete(0, tk.END)
        else:
            message_text.config(text=f"Wrong! Answer: {answer}", fg='red')
            submit_btn.config(state='disabled')
            next_btn.config(state='normal')

def isCorrect(user_ans, real_ans, try_num):
    """Check if answer is right."""
    if user_ans == real_ans:
        if try_num == 1:
            return True, 10
        else:
            return True, 5
    return False, 0

def displayResults():
    """Show final score."""
    if score >= 90:
        grade = 'A+'
    elif score >= 80:
        grade = 'A'
    elif score >= 70:
        grade = 'B'
    elif score >= 60:
        grade = 'C'
    elif score >= 50:
        grade = 'D'
    else:
        grade = 'F'
    
    final_score_text.config(text=f"Your Score: {score}/100")
    grade_text.config(text=f"Grade: {grade}")
    
    menu_screen.pack_forget()
    quiz_screen.pack_forget()
    result_screen.pack(fill='both', expand=True)

# Make window
window = tk.Tk()
window.title("Maths Quiz")
window.geometry("500x400")
window.config(bg='lightblue')

# MENU SCREEN
menu_screen = tk.Frame(window, bg='lightblue')

tk.Label(menu_screen, text="MATHS QUIZ", font=("Arial", 24, "bold"),
         bg='lightblue').pack(pady=30)

tk.Label(menu_screen, text="DIFFICULTY LEVEL", font=("Arial", 16),
         bg='lightblue').pack(pady=20)

tk.Button(menu_screen, text="1. Easy", font=("Arial", 14), bg='green',
          fg='white', width=20, command=lambda: startGame(1)).pack(pady=5)

tk.Button(menu_screen, text="2. Moderate", font=("Arial", 14), bg='orange',
          fg='white', width=20, command=lambda: startGame(2)).pack(pady=5)

tk.Button(menu_screen, text="3. Advanced", font=("Arial", 14), bg='red',
          fg='white', width=20, command=lambda: startGame(3)).pack(pady=5)

# QUIZ SCREEN
quiz_screen = tk.Frame(window, bg='lightblue')

question_text = tk.Label(quiz_screen, text="", font=("Arial", 14, "bold"),
                        bg='lightblue')
question_text.pack(pady=10)

score_text = tk.Label(quiz_screen, text="", font=("Arial", 12),
                     bg='lightblue')
score_text.pack(pady=5)

problem_text = tk.Label(quiz_screen, text="", font=("Arial", 28, "bold"),
                       bg='lightblue')
problem_text.pack(pady=30)

answer_box = tk.Entry(quiz_screen, font=("Arial", 18), width=10,
                     justify='center')
answer_box.pack(pady=20)
answer_box.bind('<Return>', lambda e: submitAnswer())

submit_btn = tk.Button(quiz_screen, text="Submit", font=("Arial", 12),
                      bg='blue', fg='white', width=15,
                      command=submitAnswer)
submit_btn.pack(pady=5)

next_btn = tk.Button(quiz_screen, text="Next", font=("Arial", 12),
                    bg='green', fg='white', width=15,
                    command=showNextQuestion, state='disabled')
next_btn.pack(pady=5)

message_text = tk.Label(quiz_screen, text="", font=("Arial", 14, "bold"),
                       bg='lightblue')
message_text.pack(pady=20)

# RESULT SCREEN
result_screen = tk.Frame(window, bg='lightblue')

tk.Label(result_screen, text="QUIZ COMPLETE!", font=("Arial", 24, "bold"),
        bg='lightblue').pack(pady=30)

final_score_text = tk.Label(result_screen, text="", font=("Arial", 18),
                           bg='lightblue')
final_score_text.pack(pady=20)

grade_text = tk.Label(result_screen, text="", font=("Arial", 24, "bold"),
                     bg='lightblue')
grade_text.pack(pady=20)

tk.Button(result_screen, text="Play Again", font=("Arial", 14),
         bg='green', fg='white', width=15,
         command=displayMenu).pack(pady=10)

tk.Button(result_screen, text="Quit", font=("Arial", 14),
         bg='red', fg='white', width=15,
         command=window.quit).pack(pady=5)

# Show menu first
displayMenu()

# Start program
window.mainloop()