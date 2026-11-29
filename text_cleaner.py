import re

def clean_text(text):
    text = text.lower()
    # Keep letters, numbers, spaces, and +, #, . for C++, C#, .NET
    text = re.sub(r"[^a-z0-9\s\+\#\.]", " ", text)
    # Remove standalone periods while keeping .net
    text = re.sub(r"(?<!\w)\.(?!net\b)|\.(?=\s|$)", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text