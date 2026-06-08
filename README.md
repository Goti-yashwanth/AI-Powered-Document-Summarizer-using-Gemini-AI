# 📄 AI-Powered Document Summarizer using Gemini AI

## 📌 Project Overview

AI-Powered Document Summarizer is a Streamlit-based web application that allows users to upload PDF, DOCX, and TXT documents and generate intelligent summaries using Google Gemini AI.

## 🚀 Features

### Document Upload
- PDF Upload
- DOCX Upload
- TXT Upload

### AI Summarization
- Short Summary
- Medium Summary
- Long Summary
- Gemini AI Integration

### Document Statistics
- Word Count
- Sentence Count
- Reading Time

### Keyword Extraction
- Top Important Keywords

### Document Category Detection
- Resume
- Research Paper
- Question Bank
- Legal Document
- Medical Report
- General Document

### Sentiment Analysis
- Positive
- Neutral
- Negative

### History Tracking
- Stores previous summaries

### Download Summary
- Save generated summaries

---

## 🛠 Tech Stack

- Python
- Streamlit
- Google Gemini AI
- Pandas
- PyPDF2
- Python-Docx
- TextBlob

---

## 📂 Project Structure

```text
ai_document_summarizer/

├── app.py

├── services/
│   ├── gemini_summarizer.py
│   ├── file_handler.py
│   ├── keyword_extractor.py
│   ├── sentiment.py
│   └── category_detector.py

├── utils/
│   └── helpers.py

├── data/
│   └── history.csv

├── requirements.txt

└── README.md
```

## ▶️ Installation

```bash
pip install -r requirements.txt
```

## ▶️ Run Project

```bash
streamlit run app.py
```

## 🎯 Use Cases

- Resume Analysis
- Research Paper Summarization
- Question Bank Analysis
- Study Material Summarization
- Legal Document Analysis

## 👨‍💻 Author

**Goti Yashwanth**

B.Tech CSE (Data Science)

AI & Machine Learning Enthusiast