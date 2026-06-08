import re
from collections import Counter

def generate_summary(text, max_length=150):

    # Split by new lines and full stops
    sentences = re.split(r'[.\n]+', text)

    sentences = [
        s.strip()
        for s in sentences
        if len(s.strip()) > 20
    ]

    if len(sentences) <= 3:
        return text

    words = re.findall(
        r'\w+',
        text.lower()
    )

    freq = Counter(words)

    sentence_scores = {}

    for sentence in sentences:

        score = 0

        for word in re.findall(
            r'\w+',
            sentence.lower()
        ):

            score += freq.get(
                word,
                0
            )

        sentence_scores[sentence] = score

    if max_length <= 80:

        num_sentences = 3

    elif max_length <= 150:

        num_sentences = 8

    else:

        num_sentences = 15

    best_sentences = sorted(

        sentence_scores,

        key=sentence_scores.get,

        reverse=True

    )[:num_sentences]

    summary = "\n\n• " + "\n\n• ".join(
        best_sentences
    )

    return summary