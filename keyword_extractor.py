from collections import Counter
import re

def extract_keywords(text, top_n=10):

    words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())

    stopwords = {
        "this","that","with","from","have","were","what",
        "when","where","which","their","there","about",
        "into","using","write","define","explain"
    }

    words = [
        word
        for word in words
        if word not in stopwords
    ]

    keyword_freq = Counter(words)

    return [
        word
        for word, count in keyword_freq.most_common(top_n)
    ]