import tkinter as tk
from tkinter import filedialog, messagebox

def open_File(text):

    file_path = filedialog.askopenfilename(title = 'Select a File', initialdir = '/', filetypes = [('Text File', '*.txt')])

    if file_path:
        print(f'Selected File: {file_path}')
        with open(file_path, 'r') as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())
