import tkinter as tk
from window_management import open_apod_window, open_second_window
from navigation import select_location
from config import API_KEY

# Initial window
root = tk.Tk()
root.title("Space Habitat Selection")
root.configure(bg="#222")
root.geometry("400x200")

# Question label
question_label = tk.Label(root, text="Where do You want to build Your space habitat?", bg="#222", fg="#fff", font=("Arial", 20))
question_label.pack(pady=20)

# Buttons frame
button_frame = tk.Frame(root, bg="#222")
button_frame.pack(pady=10)

# Buttons
outer_space_btn = tk.Button(button_frame, text="Outer Space", command=lambda: select_location("Outer Space"), bg="#0074D9", fg="#fff", font=("Arial", 14), relief=tk.RAISED, padx=20, pady=5)
outer_space_btn.pack(side=tk.LEFT, padx=10)

moon_btn = tk.Button(button_frame, text="Moon", command=lambda: select_location("Moon"), bg="#0074D9", fg="#fff", font=("Arial", 14), relief=tk.RAISED, padx=20, pady=5)
moon_btn.pack(side=tk.LEFT, padx=10)

mars_btn = tk.Button(button_frame, text="Mars", command=lambda: select_location("Mars"), bg="#0074D9", fg="#fff", font=("Arial", 14), relief=tk.RAISED, padx=20, pady=5)
mars_btn.pack(side=tk.LEFT, padx=10)

root.mainloop()