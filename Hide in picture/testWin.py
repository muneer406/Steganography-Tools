import tkinter as tk
import ttkbootstrap as ttk
from tkinter import filedialog


def browse_image():
    filename = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
    if filename:
        print("Selected file:", filename)


def on_button_click():
    print("Button clicked")


def create_tab_content(tab_frame):
    # Image upload area
    upload_label = ttk.Label(tab_frame, text="Upload Image:")
    upload_label.pack()
    upload_button = ttk.Button(tab_frame, text="Browse", command=browse_image)
    upload_button.pack()

    # Text field with label
    text_label = ttk.Label(tab_frame, text="Enter Text:")
    text_label.pack()
    text_field = ttk.Entry(tab_frame)
    text_field.pack()

    # Button
    button = ttk.Button(tab_frame, text="Submit", command=on_button_click)
    button.pack()


def main():
    root = ttk.Window(themename="superhero")
    root.title("Tabbed Interface")
    root.geometry("500x400")

    notebook = ttk.Notebook(root, style='lefttab.TNotebook')
    notebook.pack(fill=tk.BOTH, expand=True)

    style = ttk.Style()
    style.configure('lefttab.TNotebook', tabwidth=300)  # Increase tab width

    # First tab
    tab1_frame = ttk.Frame(notebook)
    notebook.add(tab1_frame, text="Tab 1")
    create_tab_content(tab1_frame)

    # Second tab
    tab2_frame = ttk.Frame(notebook)
    notebook.add(tab2_frame, text="Tab 2")
    create_tab_content(tab2_frame)

    root.mainloop()


if __name__ == "__main__":
    main()
