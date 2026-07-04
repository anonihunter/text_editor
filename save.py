import tkinter as tk
from tkinter import filedialog, messagebox

def save_File(text):

    file_path = filedialog.asksaveasfilename(defaultextension = '.txt', filetypes = [('Text File', '*.txt')])

    if file_path:
        with open(file_path, 'w') as file:
            file.write(text.get(1.0, tk.END))
            messagebox.showinfo('INFO', 'File Saved Successfully')