from tkinter import *
from tkinter import filedialog, messagebox, simpledialog
from pathlib import Path
import os

root = Tk()
root.title("CRUD File Manager")
root.geometry("600x500")

text_area = Text(root, width=70, height=20)
text_area.pack(pady=10)

current_file = None


def refresh_files():
    text_area.delete(1.0, END)
    p = Path('.')
    items = list(p.rglob('*'))

    for index, file in enumerate(items):
        text_area.insert(END, f"{index+1} - {file}\n")


def create_file():
    file_name = simpledialog.askstring("Create File", "Enter file name:")

    if not file_name:
        return

    p = Path(file_name)

    if p.exists():
        messagebox.showerror("Error", "File already exists")
    else:
        content = simpledialog.askstring("Content", "Enter file content:")

        with open(file_name, 'w') as file:
            file.write(content if content else "")

        messagebox.showinfo("Success", "File created")
        refresh_files()


def read_file():
    file_name = simpledialog.askstring("Read File", "Enter file name:")

    if not file_name:
        return

    p = Path(file_name)

    if p.exists():
        with open(file_name, 'r') as file:
            content = file.read()

        text_area.delete(1.0, END)
        text_area.insert(END, content)

    else:
        messagebox.showerror("Error", "File not found")


def update_file():
    file_name = simpledialog.askstring("Update File", "Enter file name:")

    if not file_name:
        return

    p = Path(file_name)

    if p.exists():

        option = simpledialog.askinteger(
            "Update Option",
            "1 = Overwrite\n2 = Append"
        )

        content = simpledialog.askstring(
            "Content",
            "Enter new content:"
        )

        if option == 1:
            with open(file_name, 'w') as file:
                file.write(content)

        elif option == 2:
            with open(file_name, 'a') as file:
                file.write(content)

        else:
            messagebox.showerror("Error", "Invalid option")
            return

        messagebox.showinfo("Success", "File updated")

    else:
        messagebox.showerror("Error", "File not found")


def delete_file():
    file_name = simpledialog.askstring("Delete File", "Enter file name:")

    if not file_name:
        return

    p = Path(file_name)

    if p.exists():
        os.remove(p)
        messagebox.showinfo("Success", "File deleted")
        refresh_files()

    else:
        messagebox.showerror("Error", "File not found")


def rename_file():
    file_name = simpledialog.askstring("Rename File", "Enter old file name:")

    if not file_name:
        return

    p = Path(file_name)

    if p.exists():

        new_name = simpledialog.askstring(
            "Rename File",
            "Enter new file name:"
        )

        p.rename(new_name)

        messagebox.showinfo("Success", "File renamed")
        refresh_files()

    else:
        messagebox.showerror("Error", "File not found")


Button(root, text="Refresh Files", width=20, command=refresh_files).pack(pady=5)

Button(root, text="Create File", width=20, command=create_file).pack(pady=5)

Button(root, text="Read File", width=20, command=read_file).pack(pady=5)

Button(root, text="Update File", width=20, command=update_file).pack(pady=5)

Button(root, text="Delete File", width=20, command=delete_file).pack(pady=5)

Button(root, text="Rename File", width=20, command=rename_file).pack(pady=5)

refresh_files()

root.mainloop()