
import tkinter as tk
from tkinter import messagebox
import csv
import os

# Main Window
root = tk.Tk()
root.title("Student Registration System")
root.geometry("400x500")
root.configure(bg="lightblue")
root.resizable(False, False)

# CSV File
file_name = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "students.csv"
)

# Create CSV File
def create_file():
    if not os.path.exists(file_name):
        with open(file_name, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Name", "Roll No", "Age",
                "Course", "Contact"
            ])

# Heading
tk.Label(
    root,
    text="STUDENT REGISTRATION",
    font=("Arial", 18, "bold"),
    bg="lightblue"
).pack(pady=20)

# Input Fields
fields = ["Name", "Roll No", "Age", "Course", "Contact"]
entries = {}

for field in fields:
    tk.Label(
        root,
        text=field,
        font=("Arial", 12),
        bg="lightblue"
    ).pack()

    entry = tk.Entry(root, font=("Arial", 12), width=25)
    entry.pack(pady=5)
    entries[field] = entry

# Register Function
def register():

    data = [entries[f].get().strip() for f in fields]

    if any(value == "" for value in data):
        messagebox.showerror("Error", "Please fill all fields!")
        return

    try:
        age = int(data[2])
        if age <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid age!")
        return

    try:
        create_file()

        with open(file_name, "a", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(data)

        messagebox.showinfo(
            "Success",
            "Student Registered Successfully!\n\n" +
            "\n".join(
                fields[i] + ": " + data[i]
                for i in range(5)
            )
        )

        # Clear Fields
        for entry in entries.values():
            entry.delete(0, tk.END)

        # Open CSV in Excel/default application
        if os.name == "nt":
            os.startfile(file_name)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Register Button
tk.Button(
    root,
    text="REGISTER",
    command=register,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold"),
    width=15
).pack(pady=15)

# Exit Button
tk.Button(
    root,
    text="EXIT",
    command=root.destroy,
    bg="red",
    fg="white",
    font=("Arial", 12, "bold"),
    width=15
).pack()

# Start Application
create_file()
root.mainloop()
