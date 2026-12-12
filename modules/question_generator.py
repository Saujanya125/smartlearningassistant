
import os
import time
from google import genai
from dotenv import load_dotenv

load_dotenv()


def generate_questions(text, question_type):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    client = genai.Client(api_key=api_key)

    prompts = {
        "2-Mark Questions": """
        Generate 10 important 2-mark questions.
        Give short, clear answers suitable for college exams.
        """,

        "10-Mark Questions": """
        Generate 5 important 10-mark questions.
        Give detailed, well-structured answers with headings.
        """,

        "Conceptual Questions": """
        Generate 10 conceptual and application-based questions.
        Include clear answers and explanations.
        """
    }

    prompt = f"""
    You are an expert college examination assistant.

    {prompts[question_type]}

    Base all questions and answers on the following study material.
    Do not introduce unrelated topics.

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
                    f"Unable to generate questions: {error_message}"
                )

