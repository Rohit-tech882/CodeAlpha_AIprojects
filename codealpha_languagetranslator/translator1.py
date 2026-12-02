import tkinter as tk
import requests

window = tk.Tk()
window.configure(bg="#0F172A")

window.title("CodeAlpha Language Translator")
window.geometry("800x700")

heading = tk.Label(window,text="Language Translator",font=("Arial",20,"bold"),pady=20,bg="#0F172A",fg="#38BDF8")
heading.pack()

language_frame = tk.Frame(window)
language_frame.pack(pady=20)
language_frame.configure(bg="#0F172A")

source_label = tk.Label(
    language_frame,
    text = "From:",
    bg="#0F172A",
    fg="#E2E8F0",
    font=("Arial", 11, "bold")
)
source_label.grid(row=0,column=0,padx=20)

target_label = tk.Label(
    language_frame,
    text = "To:",
    bg="#0F172A",
    fg="#E2E8F0",
    font=("Arial", 11, "bold")
)
target_label.grid(row=0,column=1,padx=20)

source_language = tk.StringVar()
target_language = tk.StringVar()

source_language.set("English")
target_language.set("Tamil")

languages = ["English","Tamil","Hindi","French","Spanish"]
language_codes = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es"
}

text_frame = tk.Frame(window)
text_frame.configure(bg="#0F172A")
text_frame.pack(pady=30)

def clear_text():
    input_box.delete("1.0",tk.END)

    output_box.config(state="normal")
    output_box.delete("1.0",tk.END)
    output_box.config(state="disabled")

clear_button = tk.Button(
    window,
    text="Clear",
    font=("Arial",12),
    width=10,
    command=clear_text
)
clear_button.config(
    bg="#334155",
    fg="#FFFFFF",
    activebackground="#475569",
    activeforeground="#FFFFFF",
    relief="flat",
    bd=0,
    cursor="hand2"
)
clear_button.pack(pady=5)

def translate_text():
    text = input_box.get("1.0", "end-1c")

    if not text.strip():
        output_box.config(state="normal")
        output_box.delete("1.0", tk.END)
        output_box.insert("1.0", "Please enter some text to translate.")
        output_box.config(state="disabled")
        return
    
    source_code = language_codes[source_language.get()]
    target_code = language_codes[target_language.get()]

    if source_code == target_code:
        output_box.config(state="normal")
        output_box.delete("1.0", tk.END)
        output_box.insert("1.0", "Please select two different languages.")
        output_box.config(state="disabled")
        return

    url = "https://translate.googleapis.com/translate_a/single"

    params = {
        "client": "dict-chrome-ex",
        "sl": source_code,
        "tl": target_code,
        "dt": "t",
        "q": text
    }   

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        translated_text = "".join(
            part[0] for part in data[0] if part[0]
        )

    except requests.exceptions.RequestException:
        translated_text = "Translation failed. Check your internet connection."

    except (ValueError, KeyError, IndexError, TypeError):
        translated_text = "Unexpected response from translation service."

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert("1.0", translated_text, "visible_text")
    output_box.config(state="disabled")


translate_button = tk.Button(
    window,
    text="Translate",
    font=("Arial",14,"bold"),
    width=15,
    command=translate_text
)
translate_button.config(
    bg="#38BDF8",
    fg="#0F172A",
    activebackground="#0EA5E9",
    activeforeground="#0F172A",
    relief="flat",
    bd=0,
    padx=20,
    pady=8,
    cursor="hand2"
)
translate_button.pack(pady=20)

input_label = tk.Label(
    text_frame,
    text="Enter text:",
    bg="#0F172A",
    fg="#E2E8F0",
    font=("Arial",12,"bold")
)
input_label.grid(row=0,column=0,sticky="w",padx=15)

output_label = tk.Label(
    text_frame,
    text="Translation",
    bg="#0F172A",
    fg="#E2E8F0",
    font=("Arial",12,"bold")
)
output_label.grid(row=0,column=1,sticky="w",padx=15)

def update_count(event=None):
    text = input_box.get("1.0", "end-1c")
    count = len(text)

    character_count.config(
        text=f"Characters: {count}"
    )

input_box = tk.Text(
    text_frame,
    height=10,
    width=35
)
input_box.config(
    bg="#1E293B",
    fg="#FFFFFF",
    insertbackground="#FFFFFF",
    relief="solid",
    bd=1,
    highlightthickness=1,
    highlightbackground="#334155",
    highlightcolor="#38BDF8",
    padx=10,
    pady=10
)

input_box.bind("<KeyRelease>", update_count)
input_box.grid(row=1,column=0,padx=15)

output_box = tk.Text(
    text_frame,
    height=10,
    width=35
)
output_box.config(
    fg="#E5E7EB",
    bg="#1E293B",
    relief="solid",
    bd=1,
    highlightthickness=1,
    highlightbackground="#334155",
    highlightcolor="#38BDF8",
    padx=10,
    pady=10
)
output_box.tag_configure(
    "visible_text",
    foreground="#E5E7EB"
)
output_box.grid(row=1,column=1,padx=15)
output_box.config(state="disabled")

character_count = tk.Label(
    text_frame,
    text="Character:0",
    bg="#0F172A",
    fg="#94A3B8",
    font=("Arial",10)
)
character_count.grid(
    row=2,
    column=0,
    sticky="w",
    padx=5,
    pady=15
)

source_menu = tk.OptionMenu(
    language_frame,
    source_language,
    *languages
)
source_menu.config(
    bg="#2563EB",
    fg="#FFFFFF",
    activebackground="#1D4ED8",
    activeforeground="#FFFFFF",
    highlightthickness=0,
    bd=0
)

source_menu["menu"].config(
    bg="#1E40AF",
    fg="#FFFFFF",
    activebackground="#38BDF8",
    activeforeground="#0F172A"
)
source_menu.grid(row=1,column=0,padx=20)

target_menu = tk.OptionMenu(
    language_frame,
    target_language,
    *languages,
)
target_menu.config(
    bg="#2563EB",
    fg="#FFFFFF",
    activebackground="#1D4ED8",
    activeforeground="#FFFFFF",
    highlightthickness=0,
    bd=0
)

target_menu["menu"].config(
    bg="#1E40AF",
    fg="#FFFFFF",
    activebackground="#38BDF8",
    activeforeground="#0F172A"
)
target_menu.grid(row=1,column=1,padx=20)

window.mainloop()