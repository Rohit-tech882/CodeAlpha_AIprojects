
# Language Translator

A Python-based Language Translator application developed as part of the CodeAlpha Internship Task 1.

This application provides a simple graphical interface that allows users to translate text between multiple languages using an online translation service.

## Features

- Translate text between multiple languages.
- Supports English, Tamil, Hindi, French and Spanish.
- Simple and interactive Tkinter GUI.
- Language selection through dropdown menus.
- Input validation and error handling.
- Character counter for input text.
- Clear button to reset the text fields.
- Displays translated output in a separate text area.

## Technologies Used

- Python
- Tkinter
- MyMemory Translation API
- urllib
- JSON

## Installation

No additional third-party Python packages are required.

Make sure Python is installed on your system.

## How to Run

1. Clone or download this repository.
2. Navigate to the translator project folder.
3. Run the application:

```bash
python translator.py
```

## How It Works

1. The user enters the text to be translated.
2. Selects the source and target languages.
3. The application sends a request to the MyMemory Translation API.
4. The API processes the request and returns the translated text.
5. The translated result is displayed in the application.

## Supported Languages

| Language | Code |
|---|---|
| English | en |
| Tamil | ta |
| Hindi | hi |
| French | fr |
| Spanish | es |

## Project Structure

```text
codealpha_language_translator/
│
├── translator.py
└── README.md
```

## API Used

**MyMemory Translation API**

https://mymemory.translated.net/

The application uses the MyMemory API to retrieve translated text. An active internet connection is required.

## Internship

**Organization:** CodeAlpha  
**Task:** Task 1 – Language Translator  
**Programming Language:** Python
