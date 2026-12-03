
# College FAQ Chatbot

A Python-based College FAQ Chatbot developed as part of the CodeAlpha Internship Task 2.

The chatbot uses Natural Language Processing (NLP) and machine learning techniques to understand user questions and provide relevant answers through a simple graphical interface.

## Features

- 20 predefined college-related FAQs.
- Text preprocessing using NLTK.
- Tokenization, stopword removal and stemming.
- TF-IDF vectorization.
- Cosine similarity for question matching.
- Similarity threshold for handling unknown questions.
- Interactive Tkinter GUI.
- Send and Clear Chat functionality.
- Enter key support.
- Welcome greeting message.

## Technologies Used

- Python
- NLTK
- Scikit-learn
- Tkinter

## Installation

Install the required libraries:

```bash
pip install nltk scikit-learn
```

Download the required NLTK datasets once:

```python
import nltk

nltk.download("punkt_tab")
nltk.download("stopwords")
```

## How to Run

1. Clone or download this repository.
2. Open the project folder.
3. Install the required dependencies.
4. Run the application:

```bash
python chatbot.py
```

## How It Works

1. The user enters a question.
2. NLTK preprocesses the question.
3. TF-IDF converts the processed text into numerical vectors.
4. Cosine similarity compares the user question with stored FAQs.
5. The chatbot displays the answer corresponding to the closest matching question.
6. If the similarity score is below the threshold, an appropriate fallback message is displayed.

## Project Structure

```text
codealpha_faq_chatbot/
│
├── chatbot.py
└── README.md
```

## Internship

**Organization:** CodeAlpha  
**Task:** Task 2 – FAQ Chatbot  
**Language:** Python
