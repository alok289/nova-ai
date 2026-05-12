from groq import Groq
import os
from dotenv import load_dotenv

# Load .env from the same folder as this file
load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY not found! Please set it in your .env file.")

# Configure once at startup
client = Groq(api_key=API_KEY)

def get_gemini_response(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are Nova, a helpful and friendly AI assistant. Keep your responses brief and conversational."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Sorry, I had trouble connecting to my brain (Groq). Error: {str(e)}"