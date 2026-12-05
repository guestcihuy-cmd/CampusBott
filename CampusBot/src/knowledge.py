import json
import os

DATA_PATH = os.path.join("data", "knowledge_base.json")

SUGGESTIONS = [
    "Apa itu KRS dan bagaimana cara mengisinya?",
    "Apa perbedaan IPK dan IPS?",
    "Bagaimana cara melihat KHS?",
    "Bagaimana jika jadwal kuliah bentrok?",
]

def load_knowledge_base():
    """Memuat basis pengetahuan dari file JSON."""
    if not os.path.exists(DATA_PATH):
        return []
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def get_topic_count(kb):
    """Menghitung jumlah topik unik (selain kategori Salam)."""
    topics = [item["category"] for item in kb if item["category"].lower() != "salam"]
    return len(topics)
