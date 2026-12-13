# Resume Analyzer

A Flask web application that scores a resume against a job description and generates written feedback. Built during my AI/ML internship at Emperor Solutions.

## Features
- Scores a resume against a job description using TF-IDF and sentence-embedding similarity, so it compares both the words and the meaning of the text.
- Generates written feedback from the scores using the Groq API (Llama 3.3).
- Accepts PDF, DOCX and TXT files, with fallback and error handling so unreadable files do not crash the app.
- Simple web interface built with Flask templates.

## Tech stack
Python, Flask, scikit-learn (TF-IDF), sentence embeddings (Hugging Face), Groq API (Llama 3.3)

## Project structure
- `main.py` – Flask app, file handling and scoring
- `llm_feedback.py` – feedback generation with the Groq API
- `templates/` – HTML pages
- `requirements.txt` – dependencies
- `Procfile` – deployment configuration

## How to run
1. Clone the repository and install the dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Set your Groq API key **(check the variable name used in `llm_feedback.py`)**:
   ```
   export GROQ_API_KEY=your_key_here
   ```
3. Start the app **(check)**:
   ```
   python main.py
   ```
4. Open the address shown in the terminal, upload a resume and paste a job description.

## What I learned
Strong matches were capped at about 30 to 35% regardless of fit. I isolated test cases until I traced it to a punctuation-handling bug in text preprocessing that produced false negatives. After the fix, test-case scores separated at 100%, 67.8% and 34%.

## Author
Manya Wadhwa
