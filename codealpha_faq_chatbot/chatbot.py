import time
import tkinter as tk
from tkinter import scrolledtext
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faqs = {"What are the college timings?":"College timings are from 8:30 AM to 4:00 PM.",
    "What is the minimum attendance required?":"Students must maintain at least 80% attendance.",
    "What courses are offered?": "We offer undergraduate and postgraduate courses in various disciplines.",
    "Is there a library?": "Yes, the college has a library with academic books and reference materials.",
    "Does the college provide transport?": "Yes, college bus facilities are available on selected routes.",
    "Are scholarships available?": "Yes, eligible students can apply for government and institutional scholarships.",
    "Is there a placement cell?": "Yes, the placement cell provides career guidance and placement assistance.",
    "Are there hostel facilities?": "Please contact the college administration for hostel availability.",
    "What are the college working days?": "The college generally operates from Monday to Friday.",
    "How can I contact the college?": "You can contact the college administration through the official college website.",
    "What is the admission process?": "Students can apply for admission through the college admission portal.",
    "Are internships provided?": "The college encourages students to participate in internships through industry collaborations.",
    "Does the college conduct events?": "Yes, technical and cultural events are conducted throughout the academic year.",
    "Are sports facilities available?": "Yes, students can participate in various indoor and outdoor sports activities.",
    "Is Wi-Fi available on campus?": "Yes, Wi-Fi facilities are available in selected areas of the campus.",
    "Are there any coding clubs?": "Students can participate in technical clubs and coding-related activities.",
    "How can I pay my college fees?": "Fee payment details are available through the college administration.",
    "Are labs available for students?": "Yes, the college provides laboratories for practical learning.",
    "Can students participate in competitions?": "Yes, students are encouraged to participate in technical and non-technical competitions.",
    "Where can I find academic updates?": "Students can check the college website and official communication channels for academic updates."
}

def preprocess(text):
    import nltk
    from nltk.tokenize import word_tokenize
    from nltk.corpus import stopwords
    from nltk.stem import PorterStemmer

    stemmer = PorterStemmer()
    stop_words = set(stopwords.words("english"))

    tokens = word_tokenize(text.lower())
    clean_tokens = [
        word for word in tokens
        if word.isalpha()
    ]

    filtered_tokens = [
        word for word in clean_tokens
        if word not in stop_words
    ]

    stemmed_words = [
        stemmer.stem(words)
        for words in filtered_tokens
    ]

    return " ".join(stemmed_words)

questions = list(faqs.keys())

processed_question = [
    preprocess(question)
    for question in questions
]

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(processed_question)

def clear_chat():
    chat_area.config(state="normal")
    chat_area.delete("1.0", tk.END)
    chat_area.config(state="disabled")

def send_message():
    message = user_input.get().strip()

    if not message:
        return

    chat_area.config(state="normal")
    chat_area.insert(tk.END, "You: " + message + "\n", "user")

    processed_message = preprocess(message)

    user_vector = vectorizer.transform([processed_message])

    similarity_scores = cosine_similarity(
        user_vector,
        tfidf_matrix
    )

    best_match_index = similarity_scores.argmax()
    best_score = similarity_scores[0][best_match_index]

    if best_score >= 0.2:
        matched_question = questions[best_match_index]
        response = faqs[matched_question]
    else:
        response = "Sorry, I don't know the answer to that question."

    chat_area.insert(tk.END, "Bot: " + response + "\n\n", "bot")

    user_input.delete(0, tk.END)

    chat_area.config(state="disabled")
    chat_area.see(tk.END)

root = tk.Tk()
root.title("College FAQ Chatbot")
root.geometry("600x700")
root.configure(bg="#102A27")

root.resizable(False, False)

heading = tk.Label(
    root,
    text="COLLEGE FAQ ASSISTANT",
    font=("Arial", 20, "bold"),
    bg="#102A27",
    fg="#34D399"
)

heading.pack(pady=20)

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 11),
    bg="#1F3D36",
    fg="#F0FDF4",
    insertbackground="white",
    state="disabled"
)

chat_area.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

chat_area.tag_configure(
    "user",
    foreground="#34D399",
    font=("Arial", 11, "bold")
)

chat_area.tag_configure(
    "bot",
    foreground="#F0FDF4",
    font=("Arial", 11)
)

chat_area.config(state="normal")
chat_area.insert(
    tk.END,
    "Bot: Hello! Welcome to the College FAQ Assistant. 👋\n"
    "I'm here to help you with college-related questions.\n"
    "Feel free to ask me anything!\n\n",
    "bot"
)
chat_area.config(state="disabled")

input_frame = tk.Frame(
    root,
    bg="#102A27"
)

input_frame.pack(fill=tk.X, padx=20, pady=15)

user_input = tk.Entry(
    input_frame,
    font=("Arial", 12),
    bg="#1F3D36",
    fg="#F0FDF4",
    insertbackground="white",
    relief=tk.FLAT
)

user_input.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    ipady=12,
    padx=(0, 10)
)

clear_button = tk.Button(
    input_frame,
    text="Clear Chat",
    command=clear_chat,
    bg="#10B981",
    fg="#102A27",
    activebackground="#34D399",
    activeforeground="#102A27",
    relief=tk.FLAT,
    padx=20,
    pady=10,
    font=("Arial", 11, "bold"),
    cursor="hand2"
)

clear_button.pack(side=tk.LEFT, padx=5)

send_button = tk.Button(
    input_frame,
    text="SEND",
    font=("Arial", 11, "bold"),
    bg="#10B981",
    fg="#102A27",
    activebackground="#34D399",
    activeforeground="#102A27",
    relief=tk.FLAT,
    padx=20,
    pady=10,
    command=send_message
)

send_button.pack(side=tk.RIGHT)

user_input.bind("<Return>", lambda event: send_message())

root.mainloop()