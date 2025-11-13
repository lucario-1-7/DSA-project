import tkinter as tk
from tkinter import messagebox, simpledialog

# Load dictionary data
dictionary = {}
file = open("wordsForDictionary.txt", "r", encoding="utf-8")

for line in file:
    line = line.strip()

    if not line or " " not in line:
        continue   # skip blank or broken lines

    word, meaning = line.split(" ", 1)
    dictionary[word] = meaning


# --- FUNCTIONS ---

def search_word(event=None):
    word = entry.get().strip().lower()
    meaning_label.config(text=dictionary.get(word, "Word not found"))


def update_suggestions(event=None):
    typed = entry.get().lower()
    listbox.delete(0, tk.END)
    if typed:
        for w in dictionary:
            if w.startswith(typed):
                listbox.insert(tk.END, w)


def apply_suggestion(event):
    if listbox.curselection():
        word = listbox.get(listbox.curselection())
        entry.delete(0, tk.END)
        entry.insert(0, word)
        search_word()


def add_word():
    word = simpledialog.askstring("Add Word", "Enter new word:").lower().strip()
    meaning = simpledialog.askstring("Add Meaning", "Enter meaning:").strip()

    if not word or not meaning:
        messagebox.showerror("Error", "Both fields required.")
        return

    dictionary[word] = meaning
    with open("wordsForDictionary.txt", "a", encoding="utf-8") as f:
        f.write(f"\n{word} {meaning}")
    messagebox.showinfo("Success", f"Added '{word}'")

def delete_word():
    word = entry.get().strip().lower()

    if not word:
        messagebox.showerror("Error", "Enter a word to delete.")
        return

    if word not in dictionary:
        messagebox.showerror("Error", f"'{word}' not found.")
        return

    # Confirm delete
    if not messagebox.askyesno("Confirm Delete", f"Delete '{word}' from dictionary?"):
        return

    # Remove from dictionary in memory
    del dictionary[word]

    # Rewrite dictionary file without the removed word
    with open("wordsForDictionary.txt", "w", encoding="utf-8") as f:
        for w, m in dictionary.items():
            f.write(f"{w} {m}\n")

    entry.delete(0, tk.END)
    meaning_label.config(text="")

    messagebox.showinfo("Deleted", f"'{word}' removed successfully.")



# --- UI SETUP (Dark Theme) ---

app = tk.Tk()
app.title("Dictionary App (Trie Based)")
app.geometry("460x550")
app.configure(bg="#1e1e1e")

# Search Box
entry = tk.Entry(app, font=("Segoe UI", 14), bg="#2d2d2d", fg="white",
                 insertbackground="white", relief="flat", width=25)
entry.pack(pady=15)
entry.bind("<KeyRelease>", update_suggestions)

# Search Button
search_button = tk.Button(app, text="Search", font=("Segoe UI", 12),
                          bg="#3a3a3a", fg="white", activebackground="#505050",
                          relief="flat", command=search_word)
search_button.pack(pady=5)

# Suggestions List
listbox = tk.Listbox(app, height=8, bg="#2d2d2d", fg="white",
                     selectbackground="#505050", relief="flat")
listbox.pack(pady=8)
listbox.bind("<<ListboxSelect>>", apply_suggestion)

# Meaning Display
meaning_label = tk.Label(app, text="", font=("Segoe UI", 13),
                         bg="#1e1e1e", fg="white", wraplength=420, justify="left")
meaning_label.pack(pady=25)

# Add Word Button
add_button = tk.Button(app, text="Add New Word", font=("Segoe UI", 12),
                       bg="#4b8cff", fg="white", activebackground="#3575d1",
                       relief="flat", command=add_word)
add_button.pack(pady=10)

# Delete Word Button
delete_button = tk.Button(app, text="Delete Word", font=("Segoe UI", 12),
                          bg="#ff4b4b", fg="white", activebackground="#d93636",
                          relief="flat", command=delete_word)
delete_button.pack(pady=5)


app.mainloop()
