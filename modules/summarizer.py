
import os
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()


def generate_summary(text):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found. Check your .env file.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are an expert study assistant.

    Divide the following study material into meaningful topics.

    For each topic:
    1. Give a clear topic heading.
    2. Write a simple and detailed summary.
    3. Highlight important points.

    Use simple language suitable for college students.

    Study Material:
    {text}
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )
            return response.text

        except Exception as e:
            error_message = str(e)

            if "503" in error_message and attempt < 2:
                time.sleep(5 * (attempt + 1))

            elif "429" in error_message:
                raise Exception(
                    "Gemini API limit reached. Please try again later."
                )

            elif "503" in error_message:
                raise Exception(
                    "Gemini server is busy. Please try again later."
                )

            else:
                raise Exception(
                    f"Unable to generate summary: {error_message}"
                )

