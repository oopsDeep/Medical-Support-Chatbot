
# Medical Support Chatbot

This is a simple chatbot that answers general health questions and collects basic medical history from users. It uses Streamlit for the chat interface and Groq for AI responses.

## Features
- Answers general health questions
- Collects user medical history step-by-step
- Shows the final medical history in JSON format
- Simple and clean chat UI

## Installation
1. Install dependencies:
pip install -r requirements.txt

markdown
Copy code

2. Create a `.env` file and add your Groq API key:
GROQ_API_KEY=your_api_key_here

shell
Copy code

## Run the App
streamlit run src/web/streamlit_app.py

pgsql
Copy code

## Example JSON Output
```json
{
  "age": 24,
  "gender": "male",
  "symptoms": ["cold", "fever"],
  "duration": "3 days",
  "allergies": ["milk"],
  "medications": ["syrup"],
  "past_conditions": ["asthma"]
}