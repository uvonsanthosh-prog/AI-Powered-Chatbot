# AI-Powered Chatbot – Customer Support System

## Project Overview
The AI-Powered Chatbot is a Python-based web application designed to answer frequently asked customer support questions using Natural Language Processing (NLP).

The chatbot understands user queries, identifies the closest matching FAQ, and provides relevant responses. It also stores conversation history in an SQLite database.

## Features
- Interactive chatbot web interface.
- NLP-based question matching using TF-IDF.
- Cosine similarity for finding relevant answers.
- Automatic fallback responses for unknown questions.
- SQLite database for storing conversations.
- Conversation history viewer.
- Responsive user interface.

## Technologies Used
- Python
- Flask
- Scikit-learn
- Natural Language Processing (NLP)
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure
```text
AI_Powered_Chatbot/
├── app.py
├── chatbot.py
├── database.py
├── intents.json
├── requirements.txt
├── README.md
├── .gitignore
├── data/
├── static/
│   ├── script.js
│   └── style.css
└── templates/
    └── index.html
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project folder:

```bash
cd AI-Powered-Chatbot
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
python app.py
```

7. Open your browser:

```text
http://127.0.0.1:5000
```

## Sample Questions
- Hello
- What courses do you offer?
- What is the course fee?
- What are your working hours?
- Will I get a certificate?
- Can I get a refund?

## Database
SQLite automatically stores user messages, chatbot responses, detected intents, confidence scores and timestamps.

## Learning Outcomes
- Understanding Python web development.
- Implementing basic NLP techniques.
- Working with Flask and REST API endpoints.
- Managing data using SQLite.
- Building an interactive web application.

## Developer
**Name:** Uvon Santhosh L

**Internship:** Python Developer Internship

## Note
This project uses sample customer-support information for demonstration purposes. Replace sample answers with verified organization information before real-world use.
