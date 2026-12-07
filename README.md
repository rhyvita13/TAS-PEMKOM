# Smart Calculus with Python

Kode pendamping buku TAS **Calculus with Python: Konsep, Komputasi, Visualisasi, dan Inovasi Pembelajaran Matematika** oleh Rahayu Ravita (S1 Pendidikan Matematika, Universitas Kristen Satya Wacana, 2026).

Isinya:

- `notebooks/` berisi 30 Jupyter Notebook, satu untuk setiap bab. Semuanya sudah dijalankan, jadi output dan grafiknya bisa dilihat langsung tanpa menjalankan ulang.
- `dashboard/` berisi aplikasi web interaktif **SMART CALCULUS WITH PYTHON** (Streamlit).

**Dashboard online:** https://pemkom-rahayuravita-202024001.risenx.my.id/
**Panduan penggunaan bergambar:** [PANDUAN.md](PANDUAN.md)

## Struktur folder

```
.
├── notebooks/              Bab01_... sampai Bab30_... (.ipynb)
├── dashboard/
│   ├── app.py              titik masuk aplikasi
│   ├── helpers.py          pembaca fungsi yang aman, fungsi bantu
│   ├── modules/            halaman per menu
│   └── requirements.txt    paket untuk dashboard saja (dipakai saat deploy)
├── requirements.txt        paket lengkap: dashboard dan notebook
└── README.md
```

## Instalasi

Perlu Python 3.10 atau lebih baru. Dari folder project:

```powershell
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

## Menjalankan notebook

```powershell
jupyter notebook notebooks
```

Buka bab yang diinginkan, lalu pilih **Run → Run All Cells**. Notebook juga bisa dibuka di VS Code (ekstensi Jupyter) atau diunggah ke Google Colab.

Setiap notebook mengikuti alur buku: *Learning Outcomes → Konsep → Derivasi → Kode Python → Visualisasi → Eksperimen → Interpretasi → Latihan*. Sel markdown di awal notebook menyebut menu dashboard yang membahas bab tersebut.

| Bagian | Bab | Topik |
|---|---|---|
| I. Fondasi | 1–5 | Python untuk matematika, fungsi dan grafik, transformasi, limit, kekontinuan |
| II. Kalkulus diferensial | 6–11 | Definisi turunan, teknik diferensiasi, turunan tingkat tinggi, ekstrem, Newton-Raphson, gradient descent |
| III. Kalkulus integral | 12–17 | Jumlah Riemann, teorema fundamental kalkulus, teknik integrasi, aplikasi integral, integrasi numerik, probabilitas |
| IV. Kalkulus lanjut | 18–25 | Deret, deret Taylor, polar dan parametrik, turunan parsial, gradien, integral lipat dua, kalkulus vektor, persamaan diferensial biasa |
| V. Inovasi pembelajaran | 26–30 | Visualisasi, kalkulus interaktif, kalkulus dalam kehidupan nyata, kalkulus dan AI, pembelajaran berbasis proyek |

## Menjalankan dashboard

```powershell
streamlit run dashboard/app.py
```

Browser akan terbuka di `http://localhost:8501`. Tekan `Ctrl+C` di terminal untuk berhenti.

### Cara menggunakan

1. Klik nama halaman di sidebar kiri (dikelompokkan per grup), atau klik tautan pada kartu di Beranda.
2. Setiap halaman mencantumkan rujukan bab (mis. *Rujukan: Bab 4*).
3. Ketik fungsi dengan sintaks Python/SymPy:
   - pangkat memakai `**`, misalnya `x**2 - 3*x + 1`
   - tulis perkalian secara eksplisit, misalnya `2*x` (bentuk `2x` biasanya terbaca, tetapi `2*x` lebih aman)
   - fungsi yang tersedia antara lain `sin`, `cos`, `tan`, `exp`, `log`, `sqrt`, `abs`, serta konstanta `pi` dan `E`
4. Gunakan slider untuk mengubah parameter. Grafik dan tabel diperbarui otomatis.
5. Bila input salah, muncul pesan kesalahan berwarna merah. Perbaiki fungsinya, aplikasi tidak perlu dimulai ulang.

### Daftar menu

| Menu | Halaman | Bab |
|---|---|---|
| Function Explorer | Python Code; Function Explorer; Parameter Exploration | 1–4, 11, 27, 28 |
| Calculus Simulator | Limit Explorer; Tangent Line Simulator; Function Optimizer; Riemann Simulator; FTC Explorer; Area Between Curves; Arc Length Lab; Sequence & Series Explorer; Taylor Series Approximation; Partial Derivative & Gradient; Double Integral Lab; ODE Solver | 4, 6, 9, 12, 13, 15, 18, 19, 21–23, 25 |
| Numerical Laboratory | Root Finder; Galat Beda Hingga; Integration Lab; Euler vs RK4 | 5, 6, 10, 16, 25 |
| Real-Life Applications | Motion Simulator; Gradient Descent Lab; Probability Lab; Population, Logistic & SIR; Projectile | 8, 11, 17, 22, 25, 26 |
| Interactive Visualization | Batik Generator; Polar & Parametrik; Solid of Revolution (3D); Surface & Tangent Plane; Vector Field Explorer | 15, 20, 21, 24 |
| Belajar | Learning Feedback; Worked Examples; Practice and Quiz | 7, 14, 27, 30 |

## Mempublikasikan dashboard (Streamlit Community Cloud)

1. Push repo ini ke GitHub sebagai repo publik.
2. Buka share.streamlit.io dan masuk dengan akun GitHub.
3. Pilih **Create app**, lalu isi repository, branch `main`, dan main file path `dashboard/app.py`.
4. Pilih **Deploy**. Paket dibaca dari `dashboard/requirements.txt`.

Aplikasi yang lama tidak dibuka akan "tidur". Pengunjung berikutnya cukup memilih tombol untuk membangunkannya.

## Catatan

- Beberapa persamaan dan soal latihan tidak terbaca lengkap saat naskah dikonversi dari Word. Bagian tersebut disusun ulang dari konteks dan diberi keterangan di notebook.
- Angka yang bergantung pada mesin, seperti waktu eksekusi, bisa berbeda dari angka di buku.
- Buku dan kode ini dikembangkan dengan bantuan kecerdasan buatan (Claude, Anthropic). Penulis memeriksa, memvalidasi, dan bertanggung jawab atas seluruh isi.
