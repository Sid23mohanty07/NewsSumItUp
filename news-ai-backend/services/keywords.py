import re
from collections import Counter

def extract_keywords(text):
    words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())
    common = Counter(words).most_common(8)
    return [w[0] for w in common]
