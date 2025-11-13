import tkinter as tk

# Load dictionary into a Python Trie structure
class TrieNode:
    def __init__(self):
        self.children = {}
        self.meaning = None

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, meaning):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.meaning = meaning

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return None
            node = node.children[char]
        return node.meaning

    def autocomplete(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        return self._collect(node, prefix)

    def _collect(self, node, prefix):
        words = []
        if node.meaning is not None:
            words.append(prefix)
        for char, nxt in node.children.items():
            words += self._collect(nxt, prefix + char)
        return words


# Load file
trie = Trie()
with open("wordsForDictionary.txt", "r") as f:
    for line in f:
        parts = line.strip().split(" ", 1)
        if len(parts) == 2:
            word, meaning = parts
            trie.insert(word.lower(), meaning)


# GUI
root = tk.Tk()
root.title("Dictionary App")
root.geometry("400x500")

search_var = tk.StringVar()

def update_suggestions(event):
    prefix = search_var.get().lower()
    suggestions = trie.autocomplete(prefix)
    listbox.delete(0, tk.END)
    for word in suggestions[:50]:  # limit displayed
        listbox.insert(tk.END, word)

def show_meaning(event):
    selected = listbox.get(listbox.curselection())
    meaning = trie.search(selected)
    meaning_label.config(text=f"{selected}: {meaning}")

entry = tk.Entry(root, textvariable=search_var, font=("Arial", 14))
entry.pack(pady=10, fill=tk.X, padx=10)
entry.bind("<KeyRelease>", update_suggestions)

listbox = tk.Listbox(root, font=("Arial", 14))
listbox.pack(pady=10, fill=tk.BOTH, expand=True)
listbox.bind("<<ListboxSelect>>", show_meaning)

meaning_label = tk.Label(root, text="", font=("Arial", 14), wraplength=380, justify="left")
meaning_label.pack(pady=10)

root.mainloop()
