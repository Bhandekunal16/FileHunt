import os
import tkinter as tk
from tkinter import ttk, messagebox
from ui import userInterface

CURRENT_PATH = "/home"
HISTORY = [] 
ALL_FOLDER_PATH = []
MATCH = []

def load_folder(folder, save_history=True):
    global CURRENT_PATH
    if save_history:
        HISTORY.append(CURRENT_PATH) 
    CURRENT_PATH = folder
    listbox.delete(*listbox.get_children())
    label.config(text=f"{folder}")
    try:
        for f in os.listdir(folder):
            path = os.path.join(folder, f)
            icon = "📁" if os.path.isdir(path) else "📄"
            listbox.insert("", "end", text=f"{icon} {f}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def go_back(event=None):
    if HISTORY:
        previous = HISTORY.pop()
        load_folder(previous, save_history=False)
    else:
        messagebox.showinfo("Info", "No previous folder")    

def get_all_files(folder='/home'):
    for root, dirs, files in os.walk(folder):
        for filename in files:
            full_path = os.path.join(root, filename)
            ALL_FOLDER_PATH.append(full_path)
    return ALL_FOLDER_PATH

def clearAllMatch():
    l2.delete(*l2.get_children())

def findAllMatch():
    m = Input.get()
    l2.delete(*l2.get_children())
    MATCH.clear()
    
    if not m: 
        l2.insert("", "end", text="⚠ Enter something to find")
        return

    for i in ALL_FOLDER_PATH:
        if m.lower() in i.lower():
            l2.insert("", "end", text=i)
            MATCH.append(i)
    if not MATCH:
        l2.insert("", "end", text="❌ No matches found!")

def on_item_open(tree, event=None):
    try:
        selected = tree.item(tree.selection()[0], "text")
        name = selected[2:] if selected.startswith(("📁","📄")) else selected
        path = os.path.join(CURRENT_PATH, name)

        if os.path.isdir(path):  
            load_folder(path)
        elif os.path.isfile(path): 
            if os.name == "nt": 
                os.startfile(path)
            else: 
                import subprocess
                subprocess.call(["xdg-open", path])
    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk(className="File Hunt")
root.title("File Hunt")
root.geometry("600x500")
root.iconphoto(False, tk.PhotoImage(file="icon.png"))

style = ttk.Style(root)
style.theme_use("clam")


top_frame = ttk.Frame(root, padding=10)
top_frame.pack(fill="x")

Input = userInterface.inputBox(ttk, top_frame)
Input.pack(side='bottom', padx=5, fill="x", expand=True)

search = userInterface.Button(ttk, top_frame, "🔍 Search", findAllMatch)
search.pack(side="left", padx=5)

clear = userInterface.Button(ttk, top_frame, "🧹 Clear", clearAllMatch)
clear.pack(side="left", padx=5)

back_btn = userInterface.Button(ttk, top_frame, "⬅ Back", go_back)
back_btn.pack(side="left", padx=5)

label_frame = ttk.LabelFrame(root, text="Current Folder", padding=5)
label_frame.pack(fill="x", padx=10, pady=5)
label = userInterface.label(ttk, label_frame, f"{CURRENT_PATH}")
label.pack(anchor="w")

paned = ttk.Panedwindow(root, orient="horizontal")
paned.pack(fill="both", expand=True, padx=10, pady=10)

listbox = ttk.Treeview(paned, show="tree")
paned.add(listbox, weight=1)
listbox.bind("<Double-1>", lambda e: on_item_open(listbox, e))
listbox.bind("<Return>", lambda e: on_item_open(listbox, e))  

l2 = ttk.Treeview(paned, show="tree")
paned.add(l2, weight=1)
l2.bind("<Double-1>", lambda e: on_item_open(l2, e))
l2.bind("<Return>", lambda e: on_item_open(l2, e))

load_folder(CURRENT_PATH, save_history=False)
folder = get_all_files()

root.bind("<BackSpace>", go_back) 
root.mainloop()
