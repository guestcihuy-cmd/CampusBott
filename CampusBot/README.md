# 🎓 CampusBot - Modular AI Assistant

Struktur proyek CampusBot yang sudah dipisahkan secara modular agar mudah dikelola dan ditambah pengetahuannya.

## 📁 Struktur Folder
- `assets/` : Tempat menyimpan logo atau gambar kampus.
- `css/style.py` : Mengatur tema warna (Mode Cerah Biru Terang & Mode Gelap Biru Tua) serta desain tombol modern.
- `data/knowledge_base.json` : **Database pengetahuan AI**. Cukup edit file ini untuk menambah topik/pertanyaan baru!
- `data/test_questions.csv` : Daftar pertanyaan uji untuk evaluasi akurasi bot.
- `src/knowledge.py` : Modul pembaca file JSON.
- `src/engine.py` : Mesin pencocokan teks (*similarity engine*).
- `tests/evaluate.py` : Skrip otomatis untuk menguji akurasi jawaban dan menyimpannya ke folder `hasil/`.
- `app.py` : File utama antarmuka Streamlit.

## 🚀 Cara Menjalankan
1. Install dependensi:
   ```bash
   pip install -r requirements.txt
   ```
2. Jalankan aplikasi:
   ```bash
   streamlit run app.py
   ```
3. Jalankan pengujian otomatis (opsional):
   ```bash
   python tests/evaluate.py
   ```
