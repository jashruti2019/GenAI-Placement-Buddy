# Placement Buddy AI🚀

Placement Buddy is a GenAI-powered assistant that analyzes past interview experiences and generates company-specific preparation guides for students.

The project synthesizes information from multiple interview experience PDFs and creates a structured report highlighting recurring interview patterns, important topics, interview rounds, and preparation tips.

---

## Problem Statement

Students often receive hundreds of interview experience documents from seniors across different years.

Finding useful information manually is time-consuming because:

* Experiences are scattered across multiple PDFs.
* Important details are repeated in different documents.
* Students have limited time before interviews.

Placement Buddy automatically analyzes these experiences and generates a concise preparation guide.

---

## Features Implemented

### Company Search

* Search interview experiences using a company name.
* Automatically finds matching company folders across multiple years.

### PDF Processing

* Reads multiple interview experience PDFs.
* Extracts text from all available documents.
* Combines information into a single knowledge source.

### Information Synthesis

* Uses Google Gemini to analyze interview experiences.
* Identifies recurring interview patterns.
* Merges duplicate information across candidates.

### Preparation Guide Generation

Generates a structured report containing:

* Company Overview (if available)
* Interview Process
* Number of Rounds
* Technical Questions
* DSA Topics
* Core Subjects Asked
* Skills Required
* Preparation Tips
* Important Observations

### Report Export

* Generates reports in Markdown format.
* Converts Markdown to HTML for better presentation.

---

## Project Structure

```text
LLM_Project/
│
├── data/
│   ├── Interview Experience 2022/
│   ├── Interview Experiences 2020-21/
│   └── ...
│
├── placement_buddy.ipynb
├── study_buddy.py
├── .env
├── company_report.md
├── company_report.html
├── README.md
└── requirements.txt
```


---

## Tech Stack

### LLM

* Google Gemini 2.5 Flash

### Python Libraries

* google-generativeai
* pypdf
* python-dotenv
* markdown

### Development Environment

* Cursor IDE
* Jupyter Notebook

---

## Workflow

```text
User enters company name
          ↓
Find matching company folders
          ↓
Read all interview PDFs
          ↓
Extract text
          ↓
Combine interview experiences
          ↓
Gemini analyzes data
          ↓
Generate preparation guide
          ↓
Export report (Markdown/HTML)
```

---

## Example Use Case

Input:

```text
Company Name: Morgan Stanley
```

Output:

* Interview rounds
* Frequently asked DSA questions
* Technical topics asked repeatedly
* Skills expected by interviewers
* Candidate preparation tips
* Overall interview insights

---


## New Feature: Study Buddy AI 📚

Study Buddy AI is an educational assistant built using Streamlit and Gemini.

The assistant helps students learn directly from their notes, lecture PDFs, and study materials.

### Features

#### PDF Upload

- Upload lecture notes, textbooks, or study PDFs.
- Automatically extracts text from uploaded documents.

#### AI-Powered Teaching

- Explains concepts in beginner-friendly language.
- Teaches like a friend rather than a textbook.
- Uses analogies and real-world examples.

#### Complete Concept Coverage

- Identifies topics present in the document.
- Generates a learning roadmap.
- Creates a coverage checklist.
- Explains concepts systematically.

#### Personalized Learning

- Assumes zero prior knowledge.
- Explains technical terms and jargon.
- Breaks complex ideas into smaller parts.

#### Study Notes Export

- Generates downloadable PDF notes from AI explanations.
- Allows students to save and revise learned content later.

### Workflow

```text
Upload PDF
      ↓
Extract Text
      ↓
Gemini Analyzes Content
      ↓
Generate Learning Roadmap
      ↓
Teach Concepts
      ↓
Generate Study Notes
      ↓
Download PDF Notes
````

```
```
```markdown
### Additional Libraries

* streamlit
* reportlab
```

## Future Improvements 
* Make Proper Frontend and Connect all these Features
* Make interactive chatbot for doubts

## In Interview Experiences Feature
* Topic frequency analysis
* Interactive Q&A with interview experiences
* PDF report export
* Company-wise knowledge base
* Streamlit web interface
* Retrieval-Augmented Generation (RAG)

## In Teaching Assistant Feature
* Topic-wise navigation for Study Buddy
* Interactive quizzes and assessments
* Chat with uploaded notes
* Progress tracking dashboard
* Concept revision mode
* Flashcard generation
* RAG-based learning assistant


---
## How to use
```text
Make .env File
GEMINI_API_KEY=AQ.Axxxxxxxxxxxxxxxxxxxx

make data/ and upload the interview experience folders

To use StudyBuddy Feature use command
python -m streamlit run study_buddy.py


````
## Author

Shruti Jadhav

Pre Final Year B.Tech Computer Engineering Student

Sardar Patel Institute of Technology, Mumbai
