import tkinter as tk

from open import open_File
from save import save_File
from find import find_text

root = tk.Tk()
root.title('Text Editor')
root.geometry('800x600')

# Text Area

text = tk.Text(
    root,
    wrap = tk.WORD,
    font = ('Helvetica', 12),
    fg = 'Black',
    padx = 10,
    pady = 10 
    
)

text.pack(expand = tk.YES,
          fill = tk.BOTH)

# Function

def new_File():
    text.delete(1.0, tk.END)

# Menu

menu = tk.Menu(root)
root.config(menu = menu)
file_menu = tk.Menu(menu)

menu.add_cascade(label=' ')
menu.add_cascade(label='File', menu = file_menu)
file_menu.add_command(label='New', command=new_File)
file_menu.add_command(label='Open a File', command=lambda: open_File(text))
file_menu.add_command(label='Save as', command=lambda: save_File(text))
file_menu.add_command(label='Find Word', command=lambda: find_text(text))

file_menu.add_separator()

file_menu.add_command(label='Exit', command=root.quit)



status_bar = tk.Label(root,
                      text = 'Word: 0',
                      anchor = 'e')

status_bar.pack(fill=tk.X, side=tk.BOTTOM)

def update_status(event = None):
    content = text.get('1.0',  tk.END)
    words = len(content.split())
    characters = (len(content) - 1)
    curr_line = text.index(tk.INSERT).split('.')[0]

    status_bar.config(
        text=f'Words: {words} | Characters: {characters} | Line: {curr_line}'
    )

text.bind('<KeyRelease>', update_status)

root.mainloop()