def detect_category(text):

    text = text.lower()

    if "education" in text or "skills" in text:
        return "Resume"

    elif "abstract" in text or "references" in text:
        return "Research Paper"

    elif "question" in text or "question bank" in text:
        return "Question Bank"

    elif "agreement" in text or "legal" in text:
        return "Legal Document"

    elif "diagnosis" in text or "patient" in text:
        return "Medical Report"

    else:
        return "General Document"