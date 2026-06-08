import streamlit as st
import pandas as pd

from services.gemini_summarizer import generate_summary

from services.file_handler import (
    read_pdf,
    read_docx,
    read_txt
)

from utils.helpers import (
    word_count,
    sentence_count,
    reading_time
)
from services.keyword_extractor import extract_keywords
from services.sentiment import analyze_sentiment
from services.category_detector import detect_category
# -------------------------
# PAGE CONFIG
# -------------------------

st.set_page_config(
    page_title="AI Document Summarizer",
    page_icon="📄",
    layout="wide"
)

# -------------------------
# TITLE
# -------------------------

st.title("📄 AI Document Summarizer")

st.write(
    "Upload PDF, DOCX, or TXT files and generate AI-powered summaries using Gemini."
)

st.write("---")

# -------------------------
# SIDEBAR
# -------------------------

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Option",
    [
        "Document Summarizer",
        "History"
    ]
)

# -------------------------
# DOCUMENT SUMMARIZER
# -------------------------

if page == "Document Summarizer":

    uploaded_file = st.file_uploader(
        "Upload Document",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file:

        file_type = uploaded_file.name.split(".")[-1].lower()

        if file_type == "pdf":

            text = read_pdf(
                uploaded_file
            )

        elif file_type == "docx":

            text = read_docx(
                uploaded_file
            )

        else:

            text = read_txt(
                uploaded_file
            )

        # -------------------------
        # DOCUMENT STATS
        # -------------------------

        st.subheader(
            "📊 Document Statistics"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Words",
            word_count(text)
        )

        c2.metric(
            "Sentences",
            sentence_count(text)
        )

        c3.metric(
            "Reading Time",
            f"{reading_time(text)} min"
        )

        st.write("---")

        # -------------------------
        # SUMMARY TYPE
        # -------------------------

        summary_type = st.selectbox(
            "Summary Length",
            [
                "Short",
                "Medium",
                "Long"
            ]
        )

        # -------------------------
        # GENERATE SUMMARY
        # -------------------------

        if st.button(
            "Generate AI Summary"
        ):

            with st.spinner(
                "Generating Summary..."
            ):

                summary = generate_summary(
                    text,
                    summary_type
                )

            st.subheader(
                "📄 Summary"
            )

            st.success(
                summary
            )
            # -------------------------
            # DOCUMENT ANALYSIS
            # -------------------------

            st.subheader("📌 Keywords")

            keywords = extract_keywords(text)

            st.write(", ".join(keywords))

            st.subheader("📂 Document Category")

            category = detect_category(text)

            st.info(category)

            st.subheader("😊 Sentiment Analysis")

            sentiment = analyze_sentiment(text)

            st.success(sentiment)

            # -------------------------
            # SAVE HISTORY
            # -------------------------

            history = pd.DataFrame({

                "FileName":[uploaded_file.name],

                "Words":[
                    word_count(text)
                ],

                "SummaryWords":[
                    word_count(summary)
                ]

            })

            history.to_csv(
                "data/history.csv",
                mode="a",
                header=False,
                index=False
            )

            # -------------------------
            # DOWNLOAD SUMMARY
            # -------------------------

            st.download_button(
                label="⬇ Download Summary",
                data=summary,
                file_name="summary.txt",
                mime="text/plain"
            )

# -------------------------
# HISTORY PAGE
# -------------------------

elif page == "History":

    st.subheader(
        "📜 Summary History"
    )

    try:

        history = pd.read_csv(
            "data/history.csv"
        )

        st.dataframe(
            history,
            use_container_width=True
        )

    except:

        st.warning(
            "No history found."
        )

# -------------------------
# FOOTER
# -------------------------

st.write("---")

st.caption(
    "Built with ❤️ using Streamlit + Gemini AI"
)