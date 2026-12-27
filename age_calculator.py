import tkinter as tk
from datetime import date

def calculate_age():
    try:
      
        name = name_entry.get().strip()
        birth_day = int(day_entry.get())
        birth_month = int(month_entry.get())
        birth_year = int(year_entry.get())


        if not name:
            result_label.config(text="Please enter your name.", fg="#D32F2F")
            return

        today = date.today()
        birth_date = date(birth_year, birth_month, birth_day)
        if birth_date > today:
            result_label.config(text="Birth date cannot be in the future!", fg="#D32F2F")
            return
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

       
        message = f"Hey {name}! You are currently {age} years old."
        result_label.config(text=message, fg="#1B5E20")

    except ValueError:
        result_label.config(text="Please enter a valid numerical date, month, and year.", fg="#D32F2F")
root = tk.Tk()
root.geometry("400x400")
root.resizable(False, False)
root.title("Age Calculator App")

bg_color = "#E3F2FD"
root.configure(bg=bg_color)

header_label = tk.Label(
    root, 
    text="Age Calculator", 
    font=("Arial", 18, "bold"), 
    bg=bg_color, 
    fg="#0D47A1"
)
header_label.grid(row=0, column=0, columnspan=2, pady=(25, 20))

label_style = {"font": ("Arial", 11, "bold"), "bg": bg_color, "fg": "#1E3A8A"}
entry_style = {"font": ("Arial", 11), "width": 20, "bd": 2, "relief": "groove"}


tk.Label(root, text="Name:", **label_style).grid(row=1, column=0, padx=(40, 10), pady=8, sticky="e")
name_entry = tk.Entry(root, **entry_style)
name_entry.grid(row=1, column=1, padx=(0, 40), pady=8, sticky="w")


tk.Label(root, text="Date (DD):", **label_style).grid(row=2, column=0, padx=(40, 10), pady=8, sticky="e")
day_entry = tk.Entry(root, **entry_style)
day_entry.grid(row=2, column=1, padx=(0, 40), pady=8, sticky="w")


tk.Label(root, text="Month (MM):", **label_style).grid(row=3, column=0, padx=(40, 10), pady=8, sticky="e")
month_entry = tk.Entry(root, **entry_style)
month_entry.grid(row=3, column=1, padx=(0, 40), pady=8, sticky="w")


tk.Label(root, text="Year (YYYY):", **label_style).grid(row=4, column=0, padx=(40, 10), pady=8, sticky="e")
year_entry = tk.Entry(root, **entry_style)
year_entry.grid(row=4, column=1, padx=(0, 40), pady=8, sticky="w")

calc_button = tk.Button(
    root,
    text="Calculate Age",
    font=("Arial", 12, "bold"),
    bg="#1976D2",
    fg="white",
    activebackground="#1565C0",
    activeforeground="white",
    padx=15,
    pady=6,
    cursor="hand2",
    command=calculate_age
)
calc_button.grid(row=5, column=0, columnspan=2, pady=20)
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg=bg_color,
    wraplength=340,
    justify="center"
)
result_label.grid(row=6, column=0, columnspan=2, pady=10, padx=20)

root.mainloop()
