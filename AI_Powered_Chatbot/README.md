# AI-Powered Chatbot – Customer Support System

A beginner-friendly Python internship project that answers frequently asked customer-support questions using Natural Language Processing (TF-IDF and cosine similarity). It uses Flask for the web application and SQLite to store conversation logs.

## Features
- Chat interface built with HTML, CSS and JavaScript.
- NLP-based matching of a user's question to a known FAQ.
- Confidence score and detected intent displayed with each answer.
- SQLite conversation history.
- Recent conversation-history viewer.
- Sample FAQ topics: courses, fees, duration, timings, certificates, contact and refunds.

## Requirements
- Python 3.10 or newer
- Internet connection for the first installation of Python packages

## Run on Windows (VS Code or Command Prompt)

1. Extract the ZIP file.
2. Open the extracted `AI_Powered_Chatbot` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

5. Activate it:

   ```bash
   .venv\Scripts\activate
   ```

6. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

7. Start the application:

   ```bash
   python app.py
   ```

8. Open this address in your browser:

   `http://127.0.0.1:5000`

## Try these questions
- Hi
- What courses do you offer?
- Do you teach Python?
- What is the course fee?
- How long is the course?
- What are your working hours?
- Will I get a certificate?
- Can I get a refund?
- Thank you

Try an unrelated question too. The chatbot should give a fallback response when it cannot find a sufficiently close FAQ match.

## Where is the conversation data stored?
The app automatically creates `data/chat_history.db` when it first runs. The `/history` endpoint and **View history** button show recent saved messages.

## Customize the chatbot
Edit `intents.json` to add your own FAQ topics. Each intent needs:
- `tag`: a short category name.
- `questions`: different ways a user might ask the same question.
- `answer`: the response displayed by the chatbot.

Restart the Flask application after changing the FAQ data.

## Project structure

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

## Technology explanation
- **Python:** main programming language.
- **Flask:** handles web pages and chat API requests.
- **TF-IDF:** converts FAQ questions into numerical text vectors.
- **Cosine similarity:** finds the FAQ question most similar to the user's message.
- **SQLite:** stores each user message and chatbot response.

## Important notes
This is an internship demonstration project. The organization name, course details, support hours and policies are sample content. Replace them with verified information before presenting it as a real organization's chatbot.

For a public production deployment, configure a strong secret key, disable Flask debug mode, add rate limiting and authentication for conversation history, and deploy behind a production WSGI server.
