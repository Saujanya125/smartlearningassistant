# Smart Learning Assistant

An AI-powered learning application built using Python, Streamlit, and Google Gemini.

## Features

- **Multiple Input Methods:** Upload PDF, TXT, enter text, or provide a YouTube URL.
- **AI Summary:** Generate concise study summaries.
- **Question Generation:** Generate 2-mark, 10-mark, and conceptual questions.
- **Interactive Quiz:** Test your understanding with MCQs, instant feedback, and scores.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyPDF

## Installation and Setup

1. Clone this repository.
2. Install the required packages:

   `pip install -r requirements.txt`

3. Create a `.env` file in the project folder.
4. Add your Gemini API key:

   `GEMINI_API_KEY=your_api_key_here`

5. Run the application:

   `streamlit run app.py`

## Note

A valid Google Gemini API key is required to use the AI features.