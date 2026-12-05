import re
from difflib import SequenceMatcher

def normalize(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text)

def similarity(a, b):
    """Menghitung kemiripan sederhana antara dua teks."""
    a_norm, b_norm = normalize(a), normalize(b)
    if not a_norm or not b_norm:
        return 0.0

    sequence_score = SequenceMatcher(None, a_norm, b_norm).ratio()
    a_words, b_words = set(a_norm.split()), set(b_norm.split())
    word_score = len(a_words & b_words) / max(len(a_words | b_words), 1)
    return (0.45 * sequence_score) + (0.55 * word_score)

def find_answer(question, knowledge_base, threshold):
    """Mencari jawaban terbaik dari knowledge base berdasarkan skor kemiripan."""
    best_item = None
    best_score = 0.0

    for item in knowledge_base:
        for example in item.get("questions", []):
            score = similarity(question, example)
            if score > best_score:
                best_score = score
                best_item = item

    if best_item and best_score >= threshold:
        return best_item, best_score

    return None, best_score
