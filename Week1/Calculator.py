import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# ------------------ MAIN WINDOW ------------------
root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("700x560")
root.resizable(False, False)
root.configure(bg="#ECF0F1")

# ------------------ FUNCTIONS ------------------
def calculate():
    name = entry_name.get().strip()
    roll = entry_roll.get().strip()

    if not name.isalpha():
        messagebox.showerror("Input Error", "Student name must contain only letters.")
        return

    if not roll.isdigit():
        messagebox.showerror("Input Error", "Roll number must be numeric.")
        return

    try:
        m1 = int(entry_m1.get())
        m2 = int(entry_m2.get())
        m3 = int(entry_m3.get())
        for m in (m1, m2, m3):
            if m < 0 or m > 100:
                raise ValueError
    except ValueError:
        messagebox.showerror("Input Error", "Marks must be between 0 and 100.")
        return

    total = m1 + m2 + m3
    percentage = total / 3

    if m1 < 35 or m2 < 35 or m3 < 35:
        result = "FAIL"
        grade = "F"
        color = "#C0392B"
    else:
        result = "PASS"
        color = "#27AE60"
        if percentage >= 85:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 55:
            grade = "C"
        else:
            grade = "D"

    lbl_r_name.config(text=name)
    lbl_r_roll.config(text=roll)
    lbl_r_total.config(text=f"{total} / 300")
    lbl_r_percent.config(text=f"{percentage:.2f} %")
    lbl_r_grade.config(text=grade)
    lbl_r_result.config(text=result, fg=color)
    lbl_r_date.config(text=datetime.now().strftime("%d-%m-%Y %H:%M"))

def clear_all():
    for e in (entry_name, entry_roll, entry_m1, entry_m2, entry_m3):
        e.delete(0, tk.END)
    for l in (lbl_r_name, lbl_r_roll, lbl_r_total,
              lbl_r_percent, lbl_r_grade, lbl_r_result, lbl_r_date):
        l.config(text="")

# ------------------ HEADER ------------------
header = tk.Frame(root, bg="#2C3E50", pady=12)
header.pack(fill=tk.X)

tk.Label(header, text="Student Grade Calculator",
         font=("Segoe UI", 18, "bold"),
         fg="white", bg="#2C3E50").pack()

tk.Label(header, text="A smart and user-friendly grading system",
         font=("Segoe UI", 10),
         fg="#D6EAF8", bg="#2C3E50").pack()

# ------------------ CONTENT ------------------
content = tk.Frame(root, bg="#ECF0F1", padx=25, pady=25)
content.pack(fill=tk.BOTH, expand=True)

# ------------------ LEFT PANEL ------------------
left = tk.Frame(content, bg="#EAF2F8", padx=25, pady=25)
left.grid(row=0, column=0, sticky="n")

label_bg = "#EAF2F8"

tk.Label(left, text="Student Details",
         font=("Segoe UI", 12, "bold"),
         bg=label_bg).grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(left, text="Student Name:", bg=label_bg).grid(row=1, column=0, sticky="w")
entry_name = tk.Entry(left, width=25, relief="solid", bd=1)
entry_name.grid(row=1, column=1, pady=5)

tk.Label(left, text="Roll Number:", bg=label_bg).grid(row=2, column=0, sticky="w")
entry_roll = tk.Entry(left, width=25, relief="solid", bd=1)
entry_roll.grid(row=2, column=1, pady=5)

tk.Label(left, text="Subject Marks",
         font=("Segoe UI", 12, "bold"),
         bg=label_bg).grid(row=3, column=0, columnspan=2, pady=15)

tk.Label(left, text="Subject 1:", bg=label_bg).grid(row=4, column=0, sticky="w")
entry_m1 = tk.Entry(left, width=25, relief="solid", bd=1)
entry_m1.grid(row=4, column=1, pady=5)

tk.Label(left, text="Subject 2:", bg=label_bg).grid(row=5, column=0, sticky="w")
entry_m2 = tk.Entry(left, width=25, relief="solid", bd=1)
entry_m2.grid(row=5, column=1, pady=5)

tk.Label(left, text="Subject 3:", bg=label_bg).grid(row=6, column=0, sticky="w")
entry_m3 = tk.Entry(left, width=25, relief="solid", bd=1)
entry_m3.grid(row=6, column=1, pady=5)

tk.Button(left, text="Calculate",
          bg="#2C3E50", fg="white",
          font=("Segoe UI", 10, "bold"),
          width=12, command=calculate).grid(row=7, column=0, pady=15)

tk.Button(left, text="Clear",
          bg="#95A5A6",
          width=12, command=clear_all).grid(row=7, column=1, pady=15)

# ------------------ RIGHT PANEL ------------------
right = tk.Frame(content, bg="#F4F9FF", padx=25, pady=25)
right.grid(row=0, column=1, padx=25, pady=50, sticky="n")

tk.Label(right, text="Result Summary",
         font=("Segoe UI", 12, "bold"),
         bg="#F4F9FF").grid(row=0, column=0, columnspan=2, pady=10)

def result_row(text, row):
    tk.Label(right, text=text, bg="#F4F9FF").grid(row=row, column=0, sticky="w")
    lbl = tk.Label(right, text="", bg="#F4F9FF", font=("Segoe UI", 10, "bold"))
    lbl.grid(row=row, column=1, sticky="w")
    return lbl

lbl_r_name = result_row("Student Name:", 1)
lbl_r_roll = result_row("Roll Number:", 2)
lbl_r_total = result_row("Total Marks:", 3)
lbl_r_percent = result_row("Percentage:", 4)
lbl_r_grade = result_row("Grade:", 5)
lbl_r_result = result_row("Result:", 6)
lbl_r_date = result_row("Generated On:", 7)

# ------------------ FOOTER ------------------
footer = tk.Frame(root, bg="#ECF0F1")
footer.pack(fill=tk.X)

tk.Label(footer,
         text="© Student Grade Calculator | Developed Using Python and Tkinter",
         font=("Segoe UI", 9),
         bg="#ECF0F1", fg="#7F8C8D").pack(pady=5)

root.mainloop()