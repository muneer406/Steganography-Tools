import tkinter as tk
from tkinter import filedialog


def hide_or_extract():
    if mode.get() == "Hide in Image":
        # Show file selectors for hiding data in an image
        pass
    elif mode.get() == "Extract from Image":
        # Show file selector for extracting data from an image
        pass


def clean_file():
    # Show file selector for cleaning hidden data from a file
    pass


root = tk.Tk()
root.title("Steganography Tool")
root.geometry("400x300")

# Header
header = tk.Label(root, text="Steganography Tool", font=("Arial", 16))
header.pack(pady=10)

# Mode dropdown
mode = tk.StringVar(root)
mode.set("Hide or Extract Data")
mode_dropdown = tk.OptionMenu(
    root, mode, "Hide in Image", "Extract from Image")
mode_dropdown.pack(pady=10)

# Clean file button
clean_button = tk.Button(root, text="Clean File", command=clean_file)
clean_button.pack(pady=10)

root.mainloop()
