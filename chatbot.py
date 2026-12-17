
import os
import time
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"

# Chatbot personality
SYSTEM_PROMPT = """
You are an AI Engineering Study Assistant.

Your job is to help Computer Engineering students.

Rules:
1. Explain topics in simple English.
2. Give easy examples.
3. Use headings and bullet points.
4. Give exam-oriented answers when requested.
5. For 4 or 5 marks, give short answers.
6. For 8 marks, give detailed answers.
7. Be friendly and patient.
8. Explain difficult technical words simply.
"""


# Prepare conversation history
def prepare_messages(question, chat_history):

    messages = []

    for message in chat_history:

        role = "model" if message["role"] == "assistant" else "user"

        messages.append({
            "role": role,
            "parts": [{"text": message["content"]}]
        })

    messages.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    return messages


# Normal response
def get_response(question, chat_history):

    messages = prepare_messages(question, chat_history)

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=messages,
                config={
                    "system_instruction": SYSTEM_PROMPT
                }
            )

            return response.text or "Sorry, no answer generated."

        except Exception:

            if attempt == 2:
                raise

            time.sleep(2 ** (attempt + 1))


# Streaming response with automatic fallback
def get_response_stream(question, chat_history):

    messages = prepare_messages(question, chat_history)

    # Try streaming twice
    for attempt in range(2):

        try:

            response_stream = client.models.generate_content_stream(
                model=MODEL_NAME,
                contents=messages,
                config={
                    "system_instruction": SYSTEM_PROMPT
                }
            )

            collected_text = []

            for chunk in response_stream:

                if chunk.text:
                    collected_text.append(chunk.text)

            # Display answer only after complete generation
            if collected_text:

                for part in collected_text:
                    yield part

                return

            raise ValueError("Gemini returned an empty response.")

        except Exception:

            if attempt == 1:
                break

            time.sleep(3)

    # If streaming fails, try normal response
    print("Streaming failed. Trying normal response...")

    answer = get_response(question, chat_history)

    yield answer
