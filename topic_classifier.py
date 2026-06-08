def classify_document(text):

    text = text.lower()

    if "resume" in text:

        return "Resume"

    elif "research" in text:

        return "Research Paper"

    elif "agreement" in text:

        return "Legal Document"

    elif "report" in text:

        return "Report"

    else:

        return "General Document"