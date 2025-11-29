import tkinter as tk
from tkinter import messagebox
from datetime import date

# ----------------- Create Main Window -----------------
root = tk.Tk()
root.title("🎀 Cute Age Calculator 🎀")
root.geometry("450x350")
root.configure(bg="#FFF0F5")  # soft pastel lavender
root.resizable(False, False)

# ----------------- Fonts & Colors -----------------
label_font = ("Comic Sans MS", 14, "bold")
entry_font = ("Arial", 12)
button_font = ("Arial", 12, "bold")

# ----------------- Function -----------------
def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())
        today = date.today()

        # Validate month
        if not (1 <= month <= 12):
            messagebox.showwarning("Invalid Month", "Please enter the month as a number between 1 and 12!")
            return

        # Validate day based on month
        if not (1 <= day <= 31):
            messagebox.showwarning("Invalid Day", "Please enter a valid day between 1 and 31!")
            return
        if month == 2:
            if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                max_day = 29
            else:
                max_day = 28
            if day > max_day:
                messagebox.showwarning("Invalid Day", f"February in {year} has only {max_day} days!")
                return
        elif month in [4, 6, 9, 11] and day > 30:
            messagebox.showwarning("Invalid Day", f"This month has only 30 days!")
            return

        birth_date = date(year, month, day)
        if birth_date > today:
            messagebox.showerror("Invalid Date", "Your birth date cannot be in the future!")
            return

        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        result_label.config(text=f"🎉 You are {age} years old! 🎉")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter numbers only!")

# ----------------- Widgets -----------------
title_label = tk.Label(root, text="🎀 Cute Age Calculator 🎀", bg="#FFF0F5",
                       fg="#FF69B4", font=("Comic Sans MS", 18, "bold"))
title_label.pack(pady=15)

entry_frame = tk.Frame(root, bg="#FFF0F5")
entry_frame.pack(pady=10)

# Day
day_label = tk.Label(entry_frame, text="Day:", bg="#FFF0F5", fg="#FF1493", font=label_font)
day_label.grid(row=0, column=0, padx=10, pady=5, sticky="e")
day_entry = tk.Entry(entry_frame, font=entry_font, bg="#FFE4E1", fg="#C71585", width=8, justify="center")
day_entry.grid(row=0, column=1, pady=5)

# Month
month_label = tk.Label(entry_frame, text="Month (1-12):", bg="#FFF0F5", fg="#FF1493", font=label_font)
month_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
month_entry = tk.Entry(entry_frame, font=entry_font, bg="#FFE4E1", fg="#C71585", width=8, justify="center")
month_entry.grid(row=1, column=1, pady=5)

# Year
year_label = tk.Label(entry_frame, text="Year:", bg="#FFF0F5", fg="#FF1493", font=label_font)
year_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
year_entry = tk.Entry(entry_frame, font=entry_font, bg="#FFE4E1", fg="#C71585", width=8, justify="center")
year_entry.grid(row=2, column=1, pady=5)

# Calculate button
calculate_button = tk.Button(root, text="✨ Calculate Age ✨", font=button_font,
                             bg="#FFB6C1", fg="#8B0000", activebackground="#FF69B4",
                             activeforeground="#FFFFFF", relief="raised", bd=5, command=calculate_age)
calculate_button.pack(pady=20)

# Result label
result_label = tk.Label(root, text="", bg="#FFF0F5", fg="#FF1493", font=("Comic Sans MS", 16, "bold"))
result_label.pack(pady=10)

# ----------------- Run Application -----------------
root.mainloop()
