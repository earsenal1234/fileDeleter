import os
import tkinter as tk
from tkinter.messagebox import showinfo

print_pressed_previously = False
user_operating_system = os.name
file_path = ""
files_found = []

def build_main_window():
    global directory_entry, keyword_entry

    showAllDirsB = tk.Button(root, text="Print Directories", command=lambda: get_all_directories())
    confirmB = tk.Button(root, text="Find Files", command=lambda: search_files(directory_entry.get(), keyword_entry.get()))

    text1 = tk.Label(root, text="Enter Directory:")
    directory_entry = tk.Entry(root)
    text2 = tk.Label(root, text="Enter Keyword:")
    keyword_entry = tk.Entry(root)

    showAllDirsB.pack()
    text1.pack()
    directory_entry.pack()
    text2.pack()
    keyword_entry.pack()
    confirmB.pack()

def search_files(directory, keyword=""):
    directory = file_path + directory

    if not os.path.exists(directory):
        showinfo("Error", "Directory does not exist.")
        return
    
    for root, dirs, files in os.walk(directory):
        for file_name in files:
            if keyword in file_name:
                files_found.append(os.path.join(root, file_name))
    
    if not files_found:
        showinfo("Error", "No files found.")
        return

    show_files(files_found)
    
    directory_entry.delete(0, tk.END)
    keyword_entry.delete(0, tk.END)

def get_all_directories():
    global print_pressed_previously
    if print_pressed_previously:
        return
    print_pressed_previously = True
    all_dirs = tk.Text(root, height=10, width=40)
    all_dirs.pack()
    all_dirs.insert(tk.END, "\n".join(os.listdir(file_path)))

def delete_files():
    for f in files_found:
        print(repr(f), type(f))
    for file in files_found:
        print("Deleting:", file)
        os.remove(file)
    files_found.clear()

def show_files(files_found):
    for widget in root.winfo_children():
        widget.destroy()
    all_files = tk.Text(root, height=30, width=80)
    all_files.pack()
    all_files.insert(tk.END, "Files Found:\n")

    for file in files_found:  
        check_var = tk.BooleanVar(value=True)
        checkbox = tk.Checkbutton(all_files, text=file, variable=check_var)
        checkbox.var = check_var
        all_files.window_create(tk.END, window=checkbox)
        all_files.insert(tk.END, "\n")

    tk.Button(root, text="Go Back", command=go_back).pack()
    tk.Button(root, text="Delete Files", command=delete_files).pack()

def go_back():
    for widget in root.winfo_children():
        widget.destroy()
    build_main_window()

root = tk.Tk()
root.title("File Search")
root.geometry("800x600")

if user_operating_system == 'nt':
    file_path = "C:/"
elif user_operating_system == 'posix':
    file_path = "/"
else:
    file_path = "Unknown OS"
    showinfo("Unsupported operating system")
    
build_main_window()

root.mainloop()  