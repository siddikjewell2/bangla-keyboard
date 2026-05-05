import tkinter as tk

# ---------------- Munir Layout ----------------
munir = {
    # Single consonants
    "a":"আ","s":"স","d":"দ","f":"ফ","g":"গ","h":"হ",
    "j":"জ","k":"ক","l":"ল","q":"ঙ","w":"ও","e":"এ",
    "r":"র","t":"ত","y":"য","u":"উ","i":"ই","o":"ও","p":"প",
    "z":"জ","x":"ক্ষ","c":"চ","v":"ভ","b":"ব","n":"ন","m":"ম",

    # Vowel signs / matra
    "aa":"া","ii":"ী","i_":"ি","uu":"ূ","u_":"ু","e_":"ে","oi":"ৈ","o_":"ো","ou":"ৌ",

    # Common syllables
    "ka":"কা","ki":"কি","ku":"কু","ke":"কে","ko":"কো",
    "ga":"গা","gi":"গি","gu":"গু",
    "na":"না","ni":"নি","nu":"নু",
}

# ---------------- Tkinter App ----------------
class TypingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bangla Munir Unicode Typing")
        self.buffer = ""

        # Top frame
        top = tk.Frame(root)
        top.pack(fill="x")

        tk.Label(top, text="ফন্ট:").pack(side="left")
        self.font_var = tk.StringVar(value="Siyam Rupali")
        self.font_menu = tk.OptionMenu(top, self.font_var, "Siyam Rupali", "Nikosh", "SolaimanLipi")
        self.font_menu.pack(side="left")

        tk.Button(top, text="Clear", command=self.clear).pack(side="right")

        # Text widget
        self.text = tk.Text(root, font=(self.font_var.get(), 18))
        self.text.pack(fill="both", expand=True)
        self.text.bind("<Key>", self.keypress)

        # Update font when dropdown changes
        self.font_var.trace("w", lambda *args: self.text.config(font=(self.font_var.get(), 18)))

    def clear(self):
        self.text.delete("1.0", "end")
        self.buffer = ""

    def keypress(self, event):
        # Backspace handling
        if event.keysym == "BackSpace":
            self.buffer = self.buffer[:-1]
            return

        # Ignore non-character keys
        if not event.char:
            return "break"

        self.buffer += event.char

        # Check for 3,2,1 character match
        for size in [3,2,1]:
            part = self.buffer[-size:]
            if part in munir:
                self.text.insert("end", munir[part])
                return "break"

        # If no match, insert original character
        self.text.insert("end", event.char)
        return "break"

# ---------------- Run App ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = TypingApp(root)
    root.mainloop()
