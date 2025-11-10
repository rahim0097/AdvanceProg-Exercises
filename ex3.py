import tkinter as tk
from tkinter import messagebox
import os

FILE_NAME = "studentMarks.txt"

def load_students():
    """Loads all students from the file."""
    students = []
    if not os.path.exists(FILE_NAME):
        messagebox.showerror("Error", f"File '{FILE_NAME}' not found!")
        return students

    with open(FILE_NAME, "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    for line in lines[1:]:
        parts = [p.strip() for p in line.split(",")]
        if len(parts) == 6:
            sid = parts[0]
            name = parts[1]
            try:
                marks = list(map(float, parts[2:]))
                coursework = sum(marks[:3])
                exam = marks[3]
                total = coursework + exam
                percent = (total / 160) * 100
                grade = get_grade(percent)
                students.append({
                    "id": sid,
                    "name": name,
                    "coursework": coursework,
                    "exam": exam,
                    "total": total,
                    "percent": percent,
                    "grade": grade
                })
            except ValueError:
                continue
    return students


def get_grade(percent):
    """Return grade from percentage"""
    if percent >= 70: return "A"
    elif percent >= 60: return "B"
    elif percent >= 50: return "C"
    elif percent >= 40: return "D"
    else: return "F"


def format_student(s):
    """Return formatted string of a student record"""
    return (
        f"Name: {s['name']}\n"
        f"Student ID: {s['id']}\n"
        f"Coursework: {s['coursework']}/60\n"
        f"Exam: {s['exam']}/100\n"
        f"Overall %: {s['percent']:.2f}%\n"
        f"Grade: {s['grade']}\n"
        f"{'-'*35}\n"
    )

# ------------------- GUI Functions -------------------

def show_all():
    """Display all student records"""
    students = load_students()
    if not students:
        output_box.delete(1.0, tk.END)
        output_box.insert(tk.END, "No student records found.")
        return

    text = "=== All Student Records ===\n\n"
    total_percent = 0
    for s in students:
        text += format_student(s)
        total_percent += s["percent"]

    avg = total_percent / len(students)
    text += f"\nTotal students: {len(students)}"
    text += f"\nAverage percentage: {avg:.2f}%"

    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, text)


def show_individual():
    """Show one student's record"""
    students = load_students()
    name = entry_name.get().strip().lower()

    if not name:
        messagebox.showinfo("Input Needed", "Please enter a student's name.")
        return

    found = [s for s in students if s["name"].lower() == name]
    output_box.delete(1.0, tk.END)

    if found:
        output_box.insert(tk.END, format_student(found[0]))
    else:
        output_box.insert(tk.END, "No student found with that name.")


def show_highest():
    """Show student with highest total"""
    students = load_students()
    if not students:
        return
    top = max(students, key=lambda x: x["total"])
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "=== Highest Scoring Student ===\n\n")
    output_box.insert(tk.END, format_student(top))


def show_lowest():
    """Show student with lowest total"""
    students = load_students()
    if not students:
        return
    low = min(students, key=lambda x: x["total"])
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "=== Lowest Scoring Student ===\n\n")
    output_box.insert(tk.END, format_student(low))


# ------------------- Main Window -------------------

root = tk.Tk()
root.title("Student Manager")
root.geometry("600x500")
root.config(bg="#f0f0f0")

# Input area
tk.Label(root, text="Enter Student Name:", bg="#f0f0f0").pack(pady=5)
entry_name = tk.Entry(root, width=40)
entry_name.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="View All Students", width=20, command=show_all).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="View Individual", width=20, command=show_individual).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Highest Score", width=20, command=show_highest).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Lowest Score", width=20, command=show_lowest).grid(row=1, column=1, padx=5, pady=5)

# Output box
output_box = tk.Text(root, width=70, height=18, wrap=tk.WORD, font=("Consolas", 10))
output_box.pack(pady=10)

# Exit button
tk.Button(root, text="Exit", width=15, command=root.destroy, bg="#ff6666").pack(pady=5)

root.mainloop()
