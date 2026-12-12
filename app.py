
import streamlit as st
from modules.summarizer import generate_summary
from modules.question_generator import generate_questions
from modules.quiz_generator import generate_quiz
from modules.ingestion import (
    extract_pasted_text,
    extract_pdf,
    extract_txt,
    extract_youtube_transcript
)

# Page configuration
st.set_page_config(
    page_title="Smart Learning Assistant",
    page_icon="📚",
    layout="wide"
)
if "quiz_questions" not in st.session_state:
    st.session_state.quiz_questions = []

if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = {}

st.title("📚 Smart Learning & Exam Preparation Assistant")

st.write(
    "Transform your study materials into summaries, "
    "exam questions and interactive quizzes."
)

st.divider()

# Input section
st.header("1. Upload or Enter Your Study Material")

input_type = st.radio(
    "Choose your input type:",
    ["Paste Text", "Upload PDF", "Upload TXT", "YouTube URL"],
    horizontal=True
)

study_content = ""
uploaded_file = None
youtube_url = ""

# Pasted text
if input_type == "Paste Text":

    study_content = st.text_area(
        "Paste your study material:",
        height=250
    )

# PDF upload
elif input_type == "Upload PDF":

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"]
    )

# TXT upload
elif input_type == "Upload TXT":

    uploaded_file = st.file_uploader(
        "Upload your TXT",
        type=["txt"]
    )

# YouTube URL
elif input_type == "YouTube URL":

    youtube_url = st.text_input(
        "Enter YouTube video URL:"
    )

st.divider()

# Feature selection
st.header("2. Choose Your Learning Requirements")

feature = st.multiselect(
    "Select what you want:",
    [
        "Topic-wise Summary",
        "2-Mark Questions",
        "10-Mark Questions",
        "Conceptual Questions",
        "Interactive Quiz"
    ],
    default=["Topic-wise Summary"]
)

st.divider()

# Generate button
if st.button("Generate Study Material", type="primary"):
    st.session_state.quiz_questions=[]
    st.session_state.quiz_answers={}
    try:

        if input_type == "Paste Text":
            study_content = extract_pasted_text(study_content)

        elif input_type == "Upload PDF":

            if uploaded_file is None:
                st.warning("Please upload a PDF first.")
                st.stop()

            study_content = extract_pdf(uploaded_file)

        elif input_type == "Upload TXT":

            if uploaded_file is None:
                st.warning("Please upload a TXT file first.")
                st.stop()

            study_content = extract_txt(uploaded_file)

        elif input_type == "YouTube URL":

            if not youtube_url.strip():
                st.warning("Please enter a YouTube URL.")
                st.stop()

            study_content = extract_youtube_transcript(youtube_url)

        if not feature:
            st.warning("Please select at least one feature.")
            st.stop()

        # Display extracted content
        st.success("Study material extracted successfully!")

        st.write("Selected features:", ", ".join(feature))

        st.write("Total characters:", len(study_content))

        with st.expander("View extracted study material"):
            st.text(study_content)

        
        
        if "Topic-wise Summary" in feature:
            st.subheader("📚 Topic-wise Summary")

            with st.spinner("Gemini is generating your summary..."):
                summary = generate_summary(study_content)

            st.markdown(summary)
        
        question_types = [
            "2-Mark Questions",
            "10-Mark Questions",
            "Conceptual Questions"
        ]

        for question_type in question_types:
            if question_type in feature:
                st.subheader(f"📝 {question_type}")

                with st.spinner(f"Generating {question_type}..."):
                    questions = generate_questions(
                        study_content, question_type
                    )

                st.markdown(questions)

        
        if "Interactive Quiz" in feature:
            st.subheader("🧠 Interactive MCQ Quiz")
            if not st.session_state.quiz_questions:
                with st.spinner("Generating your quiz..."):
                    quiz = generate_quiz(study_content)

                st.session_state.quiz_questions = quiz
                st.session_state.quiz_answers = {}

    except Exception as e:
        st.error(str(e))


# Display Interactive Quiz
if "quiz_questions" in st.session_state:
    st.subheader("🧠 Test Your Knowledge")

    for i, q in enumerate(st.session_state.quiz_questions):
        st.write(f"**Q{i+1}. {q['question']}**")

        selected = st.radio(
            "Choose your answer:",
            q["options"],
            key=f"quiz_option_{i}",
            index=None
        )

        
        if st.button("Check Answer", key=f"check_{i}"):
            if selected is None:
                st.warning("Please select an answer first!")
            elif selected == q["answer"]:
                st.success("Correct answer! 🎉")
                st.info(f"Explanation: {q['explanation']}")
            else:
                st.error(f"Incorrect! Correct answer: {q['answer']}")
                st.info(f"Explanation: {q['explanation']}")

    if st.button("Submit Quiz"):
        score = 0

        for i, q in enumerate(st.session_state.quiz_questions):
            selected = st.session_state.get(f"quiz_option_{i}")

            if selected == q["answer"]:
                score += 1

        total = len(st.session_state.quiz_questions)

        st.success(f"Your Score: {score}/{total}")
        st.write(f"Percentage: {(score/total)*100:.2f}%")