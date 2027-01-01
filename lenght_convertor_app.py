import tkinter as tk
from tkinter import messagebox
def convert_to_cm():
    try:
        inches = float(entry_inches.get())
        centimeters = inches * 2.54
        label_result.config(text=f"{inches} inches = {centimeters:.2f} cm", fg="#1B5E20")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for inches.")
window = tk.Tk()
window.geometry("400x400")
window.title("Length Converter App")
window.configure(bg="#E3F2FD")  
label_title = tk.Label(
    window, 
    text="Inches to Centimeters Converter", 
    font=("Arial", 14, "bold"), 
    bg="#E3F2FD", 
    fg="#0D47A1"
)
label_title.pack(pady=25)
label_prompt = tk.Label(
    window, 
    text="Enter length in inches:", 
    font=("Arial", 11), 
    bg="#E3F2FD"
)
label_prompt.pack(pady=5)
entry_inches = tk.Entry(window, font=("Arial", 12), width=18, justify="center")
entry_inches.pack(pady=10)
btn_convert = tk.Button(
    window, 
    text="Convert to Centimeters", 
    font=("Arial", 11, "bold"), 
    bg="#1976D2", 
    fg="white", 
    padx=10, 
    pady=5,
    command=convert_to_cm
)
btn_convert.pack(pady=20)
label_result = tk.Label(
    window, 
    text="", 
    font=("Arial", 12, "bold"), 
    bg="#E3F2FD"
)
label_result.pack(pady=15)
window.mainloop()
