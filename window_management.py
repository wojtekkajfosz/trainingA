import tkinter as tk
from PIL import Image, ImageTk
from image_loading import set_apod_background, set_moon_background, set_mars_background

# Global variables (moved to function scope where possible)
def open_apod_window(location):
    global root, label, text_label, generate_btn, go_to_btn1, go_to_btn2
    if 'root' in globals() and root:
        root.destroy()  # Close the initial window
    root = tk.Tk()
    root.title(f"{location} Image Example")
    root.configure(bg="#222")
    root.geometry("900x900")  # Ustawienie stałego rozmiaru okna

    # Initialize labels with proper scoping
    label = tk.Label(root, bg="#222")
    label.place(x=0, y=0)  # Position at top-left corner
    text_label = tk.Label(root, text="", bg="#222", fg="#fff", font=("Arial", 18))
    text_label.place(x=0, y=700)  # Position below image

    # Set background based on location
    if location == "Moon":
        set_moon_background(label, text_label)
    elif location == "Outer Space":
        set_apod_background(label, text_label)
        # Add Generate new image button only for Outer Space
        generate_btn = tk.Button(
            root,
            text="Generate new image",
            command=lambda: set_apod_background(label, text_label),
            bg="#0074D9",
            fg="#fff",
            font=("Arial", 14),
            relief=tk.RAISED,
            padx=20,
            pady=5
        )
        generate_btn.place(x=0, y=750)  # Position below text
    elif location == "Mars":
        set_mars_background(label, text_label)

    # Add button to open second window
    open_second_btn = tk.Button(
        root,
        text="Open Second Window",
        command=open_second_window,
        bg="#0074D9",
        fg="#fff",
        font=("Arial", 14),
        relief=tk.RAISED,
        padx=20,
        pady=5
    )
    open_second_btn.place(x=0, y=800)

    # Add close button
    close_button = tk.Button(
        root,
        text="Close",
        command=root.destroy,
        bg="#444",
        fg="#fff",
        font=("Arial", 14),
        relief=tk.RAISED,
        padx=20,
        pady=5
    )
    close_button.place(x=0, y=850)

    # Add navigation buttons in the bottom-right corner
    if location == "Outer Space":
        go_to_btn1 = tk.Button(
            root,
            text="Go to: Moon",
            command=lambda: open_apod_window("Moon"),
            bg="#0074D9",
            fg="#fff",
            font=("Arial", 12),
            relief=tk.RAISED,
            padx=10,
            pady=5
        )
        go_to_btn1.place(x=750, y=850)  # Bottom-right corner
        go_to_btn2 = tk.Button(
            root,
            text="Go to: Mars",
            command=lambda: open_apod_window("Mars"),
            bg="#0074D9",
            fg="#fff",
            font=("Arial", 12),
            relief=tk.RAISED,
            padx=10,
            pady=5
        )
        go_to_btn2.place(x=850, y=850)  # Bottom-right corner
    elif location == "Moon":
        go_to_btn1 = tk.Button(
            root,
            text="Go to: Mars",
            command=lambda: open_apod_window("Mars"),
            bg="#0074D9",
            fg="#fff",
            font=("Arial", 12),
            relief=tk.RAISED,
            padx=10,
            pady=5
        )
        go_to_btn1.place(x=750, y=850)  # Bottom-right corner
        go_to_btn2 = tk.Button(
            root,
            text="Go to: Outer Space",
            command=lambda: open_apod_window("Outer Space"),
            bg="#0074D9",
            fg="#fff",
            font=("Arial", 12),
            relief=tk.RAISED,
            padx=10,
            pady=5
        )
        go_to_btn2.place(x=850, y=850)  # Bottom-right corner
    elif location == "Mars":
        go_to_btn1 = tk.Button(
            root,
            text="Go to: Moon",
            command=lambda: open_apod_window("Moon"),
            bg="#0074D9",
            fg="#fff",
            font=("Arial", 12),
            relief=tk.RAISED,
            padx=10,
            pady=5
        )
        go_to_btn1.place(x=750, y=850)  # Bottom-right corner
        go_to_btn2 = tk.Button(
            root,
            text="Go to: Outer Space",
            command=lambda: open_apod_window("Outer Space"),
            bg="#0074D9",
            fg="#fff",
            font=("Arial", 12),
            relief=tk.RAISED,
            padx=10,
            pady=5
        )
        go_to_btn2.place(x=850, y=850)  # Bottom-right corner

    root.mainloop()

def open_second_window():
    global root
    second_win = tk.Toplevel(root)
    second_win.title("Second Window")
    second_win.configure(bg="#0074D9")
    second_win.geometry("400x300")
    close_btn = tk.Button(
        second_win,
        text="Close",
        command=second_win.destroy,
        bg="#444",
        fg="#fff",
        font=("Arial", 14),
        relief=tk.RAISED,
        padx=20,
        pady=5
    )
    close_btn.pack(expand=True)