
from pypdf import PdfReader
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs


# Extract text from pasted content
def extract_pasted_text(text):
    if not text.strip():
        raise ValueError("Please enter some study material.")

    return text.strip()


# Extract text from PDF
def extract_pdf(file):
    pdf = PdfReader(file)

    text = ""

    for page in pdf.pages:
        text += page.extract_text() or ""
        text += "\n"

    if not text.strip():
        raise ValueError(
            "No readable text found in this PDF."
        )

    return text.strip()


# Extract text from TXT
def extract_txt(file):
    text = file.read().decode("utf-8", errors="replace")

    if not text.strip():
        raise ValueError("The TXT file is empty.")

    return text.strip()


# Extract YouTube video ID
def get_video_id(url):
    parsed = urlparse(url)

    if parsed.hostname in ["youtu.be", "www.youtu.be"]:
        video_id = parsed.path.lstrip("/")

    elif parsed.hostname in [
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com"
    ]:
        if parsed.path == "/watch":
            video_id = parse_qs(parsed.query).get("v", [None])[0]

        elif parsed.path.startswith(("/embed/", "/shorts/")):
            video_id = parsed.path.split("/")[2]

        else:
            video_id = None

    else:
        video_id = None

    if not video_id:
        raise ValueError("Invalid YouTube URL.")

    return video_id


# Extract YouTube transcript
def extract_youtube_transcript(url):
    video_id = get_video_id(url)

    api = YouTubeTranscriptApi()

    transcript = api.fetch(
        video_id,
        languages=["en"]
    )

    text = " ".join(
        snippet.text for snippet in transcript
    )

    if not text.strip():
        raise ValueError("No transcript found for this video.")

    return text
