import re

def fake_score(text):
    sensational_words = [
        "shocking","unbelievable","exposed","secret","lies","agenda",
        "fake","propaganda","scam","dangerous","fear","panic"
    ]

    score = 0
    bias = 0

    for word in sensational_words:
        score += text.lower().count(word)

    if "source" not in text.lower() and "report" not in text.lower():
        bias += 0.2

    if len(re.findall(r"\d+", text)) < 3:
        bias += 0.3

    fake_prob = min(score / 10, 1)
    bias_level = "Low" if bias < 0.3 else "Medium" if bias < 0.6 else "High"

    return fake_prob, bias_level
