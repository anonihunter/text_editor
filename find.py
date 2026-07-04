import tkinter as tk
from tkinter import simpledialog

def find_text(text):
    word = simpledialog.askstring('Find', 'Enter Word:')
    start = '1.0'

    text.tag_remove('highlight', '1.0', tk.END)

    while True:
        start = text.search(word, start, stopindex=tk.END)

        if not start:
            break

        end = f'{start} + {len(word)}c'

        text.tag_add('highlight', start, end)
        text.tag_config('highlight', background = 'yellow')

        start = end