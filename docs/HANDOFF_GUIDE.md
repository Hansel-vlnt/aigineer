# Panduan Estafet Antar Chat Window (`HANDOFF_GUIDE.md`)

Karena monorepo ini dipelajari **1 tahap per chat window** dan **learner membangun kodenya sendiri**, ikuti aturan ini di setiap chat window baru.

---

## 1. Aturan Emas: Panduan di `guides/` (Gitignored), Kode di `modules/` (Milik Learner)
- **AI mentor TIDAK boleh langsung menulis file implementasi di `modules/<NN>-<slug>/`** (kecuali learner meminta perbaikan bug atau review setelah mencoba sendiri).
- Semua teori, arsitektur, penjelasan fungsi, kode langkah-demi-langkah untuk diketik ulang, serta soal latihan **harus ditaruh di `guides/<NN>-<slug>.md`** (folder `guides/` sudah di-ignore di `.gitignore`).
- Learner membaca `guides/<NN>-<slug>.md`, membuat folder & file secara mandiri di `modules/<NN>-<slug>/`, mengetik kodenya sendiri, lalu menjalankan test & linter.

---

## 2. Struktur Target yang Dibangun Learner per Modul

```text
modules/<NN>-<slug>/
├── README.md                  # Ringkasan arsitektur & catatan pribadi learner
├── pyproject.toml             # Metadata & dependency spesifik modul (uv workspace)
├── src/
│   └── aigineer_<slug>/       # Implementasi production-grade yang diketik learner
├── exercises/
│   ├── __init__.py
│   ├── practice.py            # Solusi latihan bertingkat buatan learner
│   └── test_practice.py       # Test otomatis untuk latihan
└── tests/
    └── test_<slug>.py         # Unit/integration tests untuk src/
```

---

## 3. Gaya Penulisan Panduan (`guides/<NN>-<slug>.md`)
Setiap file guide wajib mengikuti pola **GeeksforGeeks — Enterprise Edition + Video-Paired Teaching**:
1. **Pasangkan dengan Video YouTube Praktisi + Timestamp Terverifikasi:** pilih 1–2 video/seri dari [RESOURCES.md](RESOURCES.md) (verifikasi URL & timestamp chapter-nya via pencarian, jangan mengarang timestamp), lalu beritahu learner segmen mana yang harus ditonton beserta hal apa yang perlu diperhatikan secara visual & penjelasan suara sebelum mengetik kode.
2. **Problem Statement & Industry Context:** masalah nyata di skala perusahaan dan jembatan dari cara pemula di video menuju standar produksi.
3. **Step-by-Step Build Guide:** panduan membuat setiap file secara berurutan, dengan rasio penjelasan lebih kaya daripada kode (baris kode ringkas, fokus memakai library standar industri).
4. **Complexity & Production Trade-offs:** tabel *Latency, Cost, Memory/VRAM, Failure Modes, Security*.
5. **Common Pitfalls & Interview Questions:** jebakan klasik dan pertanyaan interview senior.
6. **GFG Practice (Tanpa Bocoran Kunci Jawaban):** soal *Easy → Medium → Hard / Production Incident* lengkap dengan `test_practice.py` agar learner bisa menguji jawabannya sendiri.

---

## 4. Checklist Sebelum Berpindah ke Chat Window Berikutnya
1. Seluruh modul selesai diketik di `modules/<NN>-<slug>/` dan semua unit test lulus (`uv run pytest`).
2. Semua soal latihan lulus (`uv run pytest modules/<NN>-<slug>/exercises/test_practice.py`).
3. Linter bersih (`uv run ruff check .`).
4. Update status di [README.md](../README.md) menjadi `DONE`, lalu commit & push kode Anda sendiri:
   ```powershell
   git add .
   git commit -m "feat(module-NN): implement <nama-modul> and exercises"
   git push origin main
   ```

---

## 5. Template Prompt untuk Memulai Chat Window Baru

Salin prompt berikut di chat window baru ketika akan masuk ke tahap berikutnya (ganti `<NN>` dan `<nama-modul>`):

```text
Kita melanjutkan pembelajaran di monorepo `aigineer` ini.
Aturan kerja kita:
1. Baca dulu README.md, docs/CURRICULUM.md, docs/RESOURCES.md, dan docs/HANDOFF_GUIDE.md.
2. Cek kode dan hasil test yang sudah saya buat di modul sebelumnya, lalu beri review singkat jika ada yang perlu diperbaiki.
3. Setelah itu, ajarkan **Tahap <NN> (<nama-modul>)** dengan menuliskan panduan lengkap gaya GeeksforGeeks + skala industri ke file gitignored `guides/<NN>-<slug>.md` (JANGAN langsung buatkan file kode di `modules/`):
   - Penjelasan masalah produksi, arsitektur, dan trade-off skala perusahaan
   - Langkah pembuatan file & bedah fungsi-fungsi kode untuk saya ketik sendiri di `modules/<NN>-<slug>/`
   - Soal latihan bertingkat (Easy, Medium, Hard/Incident) + test verifikasinya tanpa membocorkan kunci jawaban latihan
```
