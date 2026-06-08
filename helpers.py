import math

def word_count(text):

    return len(
        text.split()
    )

def sentence_count(text):

    return len(
        text.split(".")
    )

def reading_time(text):

    return math.ceil(

        len(text.split())

        / 200

    )