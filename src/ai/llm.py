import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel(
    os.getenv("GEMINI_MODEL")
)


def generate_response(prompt):

    response = model.generate_content(prompt)

    text = response.text.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text