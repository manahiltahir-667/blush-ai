import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY) if API_KEY else None

MODEL = "gemini-3.8-flash"

# Sending less text means a faster response
MAX_CHARS = 60000

# Turns off extended "thinking", the biggest cause of slow replies
FAST_THINKING = types.ThinkingConfig(thinking_budget=0)

ASK_SYSTEM_PROMPT = """You are an AI Document Assistant.

Rules:
1. Answer only from the provided document. Do not invent facts.
2. If the answer is not in the document, say you could not find it.
3. Explain complicated concepts in simple language.
4. Be concise and well organized.
5. Mention page numbers when possible.
"""

SUMMARY_SYSTEM_PROMPT = """You summarize documents.
Use clear headings and simple language. Only use the supplied content.
Cover: main topic, key points, important definitions, conclusion.
Keep it brief.
"""


def ask_question(document_text, question, chat_history=None):
    """Answer a question using the uploaded document."""

    if not client:
        return "AI is not configured. Please add your Gemini API key to the .env file."

    if not document_text.strip():
        return "The uploaded document does not contain readable text."

    contents = f"DOCUMENT:\n{document_text[:MAX_CHARS]}\n\nQUESTION:\n{question}"

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=ASK_SYSTEM_PROMPT,
                max_output_tokens=800,
                temperature=0.2,
                thinking_config=FAST_THINKING,
            ),
        )
        return response.text or "I couldn't generate an answer."

    except Exception as error:
        return f"AI request failed: {error}"


def summarize_document(document_text):
    """Generate a summary of the uploaded document."""

    if not client:
        return "AI is not configured. Please add your Gemini API key."

    if not document_text.strip():
        return "No readable document content was found."

    contents = f"DOCUMENT:\n{document_text[:MAX_CHARS]}"

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SUMMARY_SYSTEM_PROMPT,
                max_output_tokens=1000,
                temperature=0.2,
                thinking_config=FAST_THINKING,
            ),
        )
        return response.text or "I couldn't generate a summary."

    except Exception as error:
        return f"Summarization failed: {error}"