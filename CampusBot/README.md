# CampusBot — Chatbot Asisten Informasi Akademik Mahasiswa

CampusBot adalah aplikasi chatbot asisten informasi akademik mahasiswa berbasis pengetahuan terstruktur (*retrieval* berbasis kemiripan teks menggunakan kombinasi *SequenceMatcher* dan irisan kata / *Jaccard similarity*) untuk tugas Ujian Akhir Semester (UAS) Kecerdasan Buatan Unpam (Kategori D: Chatbot / Virtual Assistant). Seluruh pemrosesan berjalan secara lokal dengan Python dan Streamlit menggunakan basis pengetahuan JSON offline, tanpa memanggil API AI eksternal.

## 1. Identitas

| | |
|---|---|
| Nama | Nasywa Hafiz Syarif |
| NIM | 241011400500 |
| Kelas | 05TPLP012 |
| Mata kuliah | Kecerdasan Buatan |

## Fitur

- **Layar sambutan**: saat aplikasi dibuka atau setelah reset, tampil *hero banner* sambutan, kartu ringkasan sistem, dan tombol saran pertanyaan cepat.
- **Mode tema dinamis**: dilengkapi sakelar di sidebar untuk beralih secara instan antara **Mode Cerah (Biru Terang)** dan **Mode Gelap (Biru Tua)** dengan desain tombol modern.
- **Riwayat percakapan**: sesi percakapan aktif disimpan di dalam *session state* browser dan ringkasannya ditampilkan di sidebar.
- **Reset percakapan**: tombol untuk membersihkan riwayat percakapan dan mengembalikan tampilan ke layar awal.
- **Penjelasan proses**: panel di sisi kanan menampilkan intent terdeteksi, bilah *confidence* / skor kemiripan dalam persen, status pencocokan, serta alur kerja sistem.
- **Mekanisme fallback**: jika skor kemiripan tertinggi berada di bawah *threshold*, chatbot menampilkan pesan fallback beserta saran kata kunci topik akademik yang tersedia.
- **Slider threshold**: mengatur ambang batas kemiripan minimum (0,10 hingga 0,90) secara langsung melalui sidebar.

## Data

- `data/knowledge_base.json`: basis pengetahuan dengan 15 intent (14 topik akademik + salam) dan lebih dari 80 contoh variasi pertanyaan beserta jawaban terstruktur.
- `data/test_questions.csv`: daftar pertanyaan uji berlabel untuk mengukur akurasi pencocokan intent secara otomatis.

## Cara Mendapatkan Kode

Pilih salah satu:
1. **Hosting Gratis Netlify**
   https://sistem-informasi-kampus.netlify.app
   
3. **Clone dari GitHub**
   ```bash
   git clone [https://github.com/username/CampusBot.git](https://github.com/username/CampusBot.git)

```

2. **Unduh ZIP dari GitHub**: buka halaman repositori, klik **Code → Download ZIP**, lalu ekstrak.
3. **Unduh ZIP dari Google Drive**: masuk ke folder CampusBot di Google Drive, unduh arsip ZIP proyek, lalu ekstrak.

## Cara Menjalankan

Membutuhkan Python 3.9 atau lebih baru.

1. **Install dependensi** dari folder proyek:
```bash
pip install -r requirements.txt

```


3. **Jalankan aplikasi Streamlit**:
```bash
streamlit run app.py

```


3. Buka alamat lokal yang muncul di terminal (biasanya `http://localhost:8501`) menggunakan browser modern (Chrome, Edge, Firefox, atau Safari).

## Pengujian

Jalankan skrip evaluasi otomatis dari folder utama proyek untuk menguji akurasi chatbot terhadap data uji:

```bash
python tests/evaluate.py

```

Skrip `tests/evaluate.py` akan mencocokkan seluruh pertanyaan di `data/test_questions.csv` terhadap `data/knowledge_base.json` dan menyimpan laporan hasil pengujiannya ke dalam `hasil/hasil_evaluasi.csv`.

## Contoh Input

* Apa itu KRS dan bagaimana cara mengisinya?
* Apa perbedaan IPK dan IPS?
* Apa syarat mengajukan skripsi?
* cara bikin ramen

Contoh terakhir menunjukkan mekanisme *fallback*: pertanyaan di luar topik akademik tidak mencapai batas *threshold* sehingga tidak dijawab dengan intent tertentu.

## Struktur Folder

Struktur berikut sesuai isi folder proyek saat ini.

```text
CampusBot/
├── README.md
├── requirements.txt
├── app.py
├── assets/
├── css/
│   └── style.py
├── data/
│   ├── knowledge_base.json
│   └── test_questions.csv
├── src/
│   ├── engine.py
│   └── knowledge.py
├── tests/
│   └── evaluate.py
└── hasil/
    └── hasil_evaluasi.csv

```

## Hasil Evaluasi

Evaluasi dilakukan menggunakan skrip `tests/evaluate.py` terhadap daftar pertanyaan uji pada `data/test_questions.csv` dengan pengaturan default threshold **0,25** dan metode gabungan *SequenceMatcher* (45%) + *Word Overlap / Jaccard* (55%). Laporan detail per pertanyaan tersimpan otomatis di `hasil/hasil_evaluasi.csv`.

## Keterbatasan

* Jawaban bersifat tetap (*rule/retrieval-based*) dari `data/knowledge_base.json` (bukan model generatif LLM).
* Tidak memiliki memori konteks berlapis antar-pertanyaan; setiap pertanyaan diproses secara independen.
* Pemahaman berbasis kemiripan karakter dan irisan kata, bukan pemrosesan semantik mendalam.
* Tidak menggunakan *stemming* bahasa Indonesia, sehingga variasi imbuhan kata dapat memengaruhi skor kemiripan.
* Cakupan terbatas pada topik informasi akademik kampus yang terdaftar di dalam basis pengetahuan.

## Penggunaan AI Generatif

Proyek ini dikerjakan dengan bantuan asisten AI generatif (Gemini, Google) untuk perancangan arsitektur modular, penulisan serta perapian kode antarmuka Streamlit dan tema CSS, perluasan variasi basis pengetahuan JSON, skrip pengujian, dan penyusunan dokumentasi. Pemilihan topik akademik, penentuan threshold, serta verifikasi akhir dilakukan oleh penulis.

## Lingkungan Uji

* Sistem operasi: Windows
* Bahasa & Framework: Python & Streamlit
* Browser: Google Chrome

```

```
