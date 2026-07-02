# Student Performance Analytics Dashboard

Dashboard interaktif Tahap 3 (Pengembangan Dashboard) untuk Tugas Besar Visualisasi Data.

## Isi Folder

- `app.py` — kode utama dashboard Streamlit
- `data_clean_merged.csv` — dataset yang sudah dibersihkan (hasil Tahap 2 EDA)
- `requirements.txt` — daftar library yang dibutuhkan

## Fitur Dashboard

- **Filter interaktif** di sidebar: Gender, Tingkat Pendapatan, Metode Belajar, Status Part-Time Job, rentang Jam Belajar, dan Grade
- **KPI Cards**: rata-rata Final Score, jam belajar, kehadiran, proporsi Grade A, dan anxiety score
- **Tab Overview**: distribusi Final Score, Grade, jam belajar, dan metode belajar
- **Tab Hubungan Antar Variabel**: scatter plot interaktif (jam belajar & kecemasan ujian vs skor), heatmap korelasi, tren sesi bimbingan
- **Tab Perbandingan Kelompok**: boxplot per Grade, perbandingan tingkat pendapatan, proporsi part-time job, jam tidur vs stres
- **Tab Data Mentah**: tabel data sesuai filter + tombol download CSV

## Cara Menjalankan di Komputer Sendiri (Lokal)

1. Pastikan Python sudah terinstall (3.9 ke atas)
2. Buka terminal/command prompt, masuk ke folder ini
3. Install library yang dibutuhkan:
   ```
   pip install -r requirements.txt
   ```
4. Jalankan dashboard:
   ```
   streamlit run app.py
   ```
5. Browser akan otomatis terbuka di `http://localhost:8501`

## Cara Deploy ke Streamlit Community Cloud (Gratis, untuk Dikumpulkan)

### Langkah 1 — Upload ke GitHub
1. Buat akun GitHub kalau belum punya: https://github.com/signup
2. Buat repository baru (klik tombol hijau **New**), beri nama misalnya `student-performance-dashboard`, set ke **Public**
3. Upload 3 file ini ke repo tersebut (`app.py`, `data_clean_merged.csv`, `requirements.txt`):
   - Cara termudah: klik **Add file > Upload files** di halaman repo GitHub, lalu drag-drop ketiga file tersebut, lalu klik **Commit changes**

### Langkah 2 — Deploy ke Streamlit Cloud
1. Buka https://share.streamlit.io dan login pakai akun GitHub kamu
2. Klik **Create app** (atau **New app**)
3. Pilih repository yang baru kamu buat (`student-performance-dashboard`)
4. Pastikan **Main file path** terisi `app.py`
5. Klik **Deploy**
6. Tunggu 1-3 menit sampai proses build selesai

### Langkah 3 — Selesai
Setelah deploy berhasil, kamu akan mendapat link publik seperti:
```
https://student-performance-dashboard-xxxxx.streamlit.app
```
Link inilah yang dikumpulkan sebagai bukti dashboard sudah ter-deploy.

## Catatan Penting

- Dashboard ini sudah divalidasi berjalan tanpa error (HTTP 200, health check OK) baik di environment lokal maupun simulasi environment bersih (venv baru)
- Jika saat deploy muncul error terkait versi library, cek di halaman **Manage app > Logs** di Streamlit Cloud untuk detail pesan error
- Dataset (`data_clean_merged.csv`) wajib ikut di-upload ke GitHub, karena `app.py` membacanya dari folder yang sama
