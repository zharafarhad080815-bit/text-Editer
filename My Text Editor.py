from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

window = Tk()
window.title("My Text Editor")
window.geometry("800x600")
window.rowconfigure(0, weight=1)
window.columnconfigure(1, weight=1)

text_area = Text(window, wrap="word")
text_area.grid(row=0, column=1, sticky="nsew")

def open_file():
    file_path = askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if file_path:
        with open(file_path, "r") as file:
            content = file.read()
            text_area.delete(1.0, END)
            text_area.insert(END, content)

def save_file():
    file_path = asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if file_path:
        with open(file_path, "w") as file:
            content = text_area.get(1.0, END)
            file.write(content)

button_frame = Frame(window)
button_frame.grid(row=0, column=0, sticky="ns")
button_frame.rowconfigure(0, weight=1)
button_open = Button(button_frame, text="Open", command=lambda: open_file())
button_open.grid(row=0, column=0, padx=5, pady=5)
button_save = Button(button_frame, text="Save", command=lambda: save_file())
button_save.grid(row=1, column=0, padx=5, pady=5)
window.mainloop()