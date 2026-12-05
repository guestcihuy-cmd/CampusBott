import csv
import os
import sys

# Tambahkan root folder ke sys.path agar bisa import modul dari src/
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.knowledge import load_knowledge_base
from src.engine import find_answer

def run_evaluation(threshold=0.25):
    kb = load_knowledge_base()
    test_file = os.path.join("data", "test_questions.csv")
    output_file = os.path.join("hasil", "hasil_evaluasi.csv")

    if not os.path.exists(test_file):
        print("File test_questions.csv tidak ditemukan.")
        return

    results = []
    correct = 0

    with open(test_file, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            q = row["question"]
            expected = row["expected_category"]
            matched, score = find_answer(q, kb, threshold)
            predicted = matched["category"] if matched else "Tidak Dikenali"
            is_correct = predicted.lower() == expected.lower()
            if is_correct:
                correct += 1
            results.append({
                "question": q,
                "expected": expected,
                "predicted": predicted,
                "score": f"{score:.2f}",
                "status": "PASS" if is_correct else "FAIL"
            })

    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["question", "expected", "predicted", "score", "status"])
        writer.writeheader()
        writer.writerows(results)

    total = len(results)
    acc = (correct / total * 100) if total > 0 else 0
    print(f"Evaluasi selesai: {correct}/{total} benar ({acc:.1f}%). Hasil disimpan ke {output_file}")

if __name__ == "__main__":
    run_evaluation()
