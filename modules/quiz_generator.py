
import os
import json
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()


def generate_quiz(text):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    Create 5 multiple-choice questions based on the study material.

    Return ONLY valid JSON in this format:

    [
        {{
            "question": "Question text",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A",
            "explanation": "Explanation of the correct answer"
        }}
    ]

    Make sure each question has exactly four options.
    The answer must exactly match one of the options.

    Study Material:
    {text}
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            result = response.text.strip()
            result = result.replace("```json", "").replace("```", "").strip()

            return json.loads(result)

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
                    f"Unable to generate quiz: {error_message}"
                )
