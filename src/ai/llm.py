import os
from dotenv import load_dotenv
import google.generativeai as genai
import json


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)
model_name = os.getenv("GEMINI_MODEL")
model = genai.GenerativeModel(model_name)


def analyze_duplicate(prompt):
    response = model.generate_content(prompt)
    result = json.loads(response.text)
    return result