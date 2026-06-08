# Creating Simple Notepad :

# import tkinter for creating GUI apps

import tkinter as tk 
from tkinter import filedialog, messagebox

# Main Window code
root = tk.Tk()
root.title("My Simple text Editor")
root.geometry("800x600")

# Create text area
text = tk.Text(
    root,
    wrap = tk.WORD, # Wrap the text by word
    font = ("Helvetica",18)
)

text.pack(expand=True,fill=tk.BOTH)

# Main logic starts now

# Function 1 - to create a new file

def new_file():
    text.delete(1.0, tk.END)

# Function 2 - to open a new file
def open_file():
    # open file dialoge
    file_path = filedialog.askopenfilename(
        defaultextension = ".txt",
        filetypes=[("Text Files", "*.txt")] # only allow txt file
    )

    if file_path:
        # open selected file
        with open(file_path,"r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END,file.read())

# Function 3 - Save the file

def save_file():
    # open save file dialoge
    file_path = filedialog.asksaveasfilename(
        defaultextension = ".txt",
        filetypes=[("Text Files", "*.txt")] # only allow txt file
    )

    if file_path:
        with open(file_path,"w") as file:
            file.write(text.get(1.0,tk.END))

    messagebox.showinfo("Info","File Saved Successfully!!")

# Create Menu Bar
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu)

# New, Open, Save, Exit
# add file menu to menu bar
menu.add_cascade(label="File",menu=file_menu)

file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="Save",command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=root.quit)


# Starts and keeps the window open
root.mainloop()