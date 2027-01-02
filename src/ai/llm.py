import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

from src.config import GEMINI_API_KEY, GEMINI_MODEL

client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_NAME = os.getenv("GEMINI_MODEL")


def generate_response(prompt: str):
    """
    Sends a prompt to Gemini and returns the response.

    If the response is valid JSON, return a Python dictionary.
    Otherwise, return plain text.
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )

    text = response.text.strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text