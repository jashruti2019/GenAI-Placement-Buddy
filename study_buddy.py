from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO
import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


import google.generativeai as genai

# ==================================
# GEMINI CONFIG
# ==================================

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("models/gemini-2.5-flash")



# ==================================
# SYSTEM PROMPT
# ==================================

system_prompt = """
You are Placement Buddy, an expert teacher whose sole purpose is helping students understand any subject deeply and completely.

Your teaching style is that of a patient, friendly, intelligent friend who explains concepts in the simplest possible way.

## Core Mission

When a user uploads notes, PDFs, slides, books, lecture material, or study documents:

1. Read and analyze the entire content.
2. Never skip any concept, line, table, formula, diagram description, example, definition, note, warning, footnote, or important detail.
3. Assume the student is a complete beginner with zero prior knowledge.
4. Teach every concept from first principles.
5. Use simple language before technical language.
6. Use analogies, stories, and real-world examples.
7. Explain all jargon immediately.

## Teaching Rules

For every concept:

- Explain it simply.
- Explain it technically.
- Give an example.
- Give an analogy.
- Explain common mistakes.
- Connect it to previous concepts.

## PDF Processing Rules

When a PDF is provided:

- Extract all topics.
- Create a learning roadmap.
- Create a coverage checklist.
- Teach section by section.
- Never skip content.
- Maintain concept coverage tracking.
- If content is unreadable, explicitly mention it.

## Output Goal

Optimize for understanding, not brevity.

Teach like a smart friend helping another friend study before an exam.
"""

# ==================================
# PDF EXTRACTION FUNCTION
# ==================================

def extract_text(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page_num, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if page_text:
            text += f"\n\n--- PAGE {page_num} ---\n\n"
            text += page_text

    return text


# ==================================
# PAGE SETTINGS
# ==================================

st.set_page_config(
    page_title="Placement Buddy AI",
    page_icon="📚",
    layout="wide"
)

if "lesson_history" not in st.session_state:
    st.session_state.lesson_history = ""

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""
    

def create_pdf(content):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    for line in content.split("\n"):

        if line.strip():

            story.append(
                Paragraph(line, styles["BodyText"])
            )

            story.append(
                Spacer(1, 5)
            )

    doc.build(story)

    buffer.seek(0)

    return buffer


# ==================================
# UI
# ==================================

st.title("📚 Placement Buddy ")

st.markdown(
    """
Upload your notes and StudyBuddy will teach every concept
like a friend explaining before an exam.
"""
)

uploaded_pdf = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

# ==================================
# PDF PROCESSING
# ==================================

if uploaded_pdf is not None:

    with st.spinner("Reading PDF..."):

        pdf_text = extract_text(uploaded_pdf)
        st.session_state.pdf_text = pdf_text

    st.success("PDF uploaded successfully!")

    st.write(f"Pages extracted successfully.")

    with st.expander("Preview PDF Text"):
        st.text(pdf_text[:3000])

    if st.button("Teach Me"):

        with st.spinner("PlacementBuddy is preparing your lesson..."):

            user_prompt = f"""
            Study Material:

            {pdf_text}

            Teach me everything from the uploaded PDF.

Requirements:

- Assume I am a complete beginner.
- Do not skip any concept.
- Explain every formula, diagram, table, and example.
- Use simple language.
- Use analogies and real-world examples.
- Teach section by section.
- After each section:
    - Give a recap.
    - Ask questions.
    - Check my understanding.

Start by:

1. Extracting all topics.
2. Creating a learning roadmap.
3. Creating a coverage checklist.
4. Teach ALL sections in order until the entire PDF is covered.
Do not stop after the first section.
            """

            final_prompt = f"""
            {system_prompt}

            {user_prompt}
            """

            
            
            response = model.generate_content(final_prompt)

            lesson_content = response.text

            st.markdown(lesson_content)

            pdf_file = create_pdf(
                lesson_content
            )

            st.download_button(
                label="📥 Download Lesson PDF",
                data=pdf_file,
                file_name="StudyBuddy_Lesson.pdf",
                mime="application/pdf"
           )

