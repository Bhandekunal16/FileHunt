class userInterface:
    def label(tk, path, text):
        return tk.Label(path, text=text)
    
    def Button(tk, path, text, fun):
        return tk.Button(path, text=text, command=fun)
    
    def listBox(tk, path):
        return tk.Listbox(path)
    
    def inputBox(tk, path):
        return tk.Entry()
        