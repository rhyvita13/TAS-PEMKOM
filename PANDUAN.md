# Panduan Penggunaan SMART CALCULUS WITH PYTHON

Panduan ini ditujukan bagi mahasiswa dan guru yang belum pernah memakai Streamlit. Dashboard ini adalah pendamping buku *Calculus with Python*: setiap halaman menghidupkan satu bab kalkulus melalui grafik, tabel, dan kontrol interaktif.

- Alamat dashboard: <https://pemkom-rahayuravita-202024001.risenx.my.id/>
- Menjalankan di komputer sendiri (setelah dependensi di `requirements.txt` terpasang), dari folder utama proyek:

```
streamlit run dashboard/app.py
```

## Daftar Isi

1. [Cara navigasi](#1-cara-navigasi)
2. [Aturan menulis fungsi](#2-aturan-menulis-fungsi)
3. [Panduan per halaman](#3-panduan-per-halaman)
   - [Function Explorer](#function-explorer)
   - [Calculus Simulator](#calculus-simulator)
   - [Numerical Laboratory](#numerical-laboratory)
   - [Real-Life Applications](#real-life-applications)
   - [Interactive Visualization](#interactive-visualization)
   - [Belajar](#belajar)
4. [Masalah umum](#4-masalah-umum)

## 1. Cara navigasi

Streamlit menampilkan aplikasi sebagai satu halaman web. Semua pilihan halaman ada di **sidebar** (panel kiri).

1. Klik nama halaman di sidebar. Halaman dikelompokkan per grup (Function Explorer, Calculus Simulator, dan seterusnya). Klik **View more** untuk menampilkan halaman lain yang tersembunyi.
2. Atau klik salah satu tautan pada kartu di **Beranda**; setiap tautan mencantumkan bab rujukannya.
3. Halaman terbuka di sisi kanan. Setiap halaman mencantumkan rujukan bab di bawah judul, dan alamatnya bisa disalin atau ditandai di browser (misalnya `/riemann-simulator`).
4. Panah di pojok kiri atas sidebar menyembunyikan atau membuka panel.

![Beranda dan sidebar](gambar/01_beranda.png)

Beranda memuat nama penyusun dan NIM, lalu enam kartu grup berisi tautan ke setiap halaman. Kontrol (kotak isian, slider, tombol pilihan) bekerja langsung: grafik dan angka diperbarui otomatis setiap kali nilainya diubah, tanpa tombol "Hitung".

## 2. Aturan menulis fungsi

Kotak fungsi memakai sintaks Python/SymPy dengan aturan berikut.

- Pangkat ditulis `**` atau `^`. Contoh: `x**2 - 3*x + 1` atau `x^2 - 3*x + 1`.
- Tulis perkalian secara eksplisit (`2*x`, bukan `2x`). Dashboard sebenarnya masih mengenali `2x`, tetapi penulisan eksplisit lebih aman dan menghindari salah tafsir.
- Gunakan tanda kurung untuk argumen fungsi: `sin(x)`, `exp(-x**2)`.
- Panjang ekspresi maksimal 200 karakter.

**Fungsi yang diizinkan:** `sin`, `cos`, `tan`, `cot`, `sec`, `csc`, `asin`, `acos`, `atan` (juga `arcsin`, `arccos`, `arctan`), `sinh`, `cosh`, `tanh`, `exp`, `ln`, `log` (keduanya logaritma natural), `sqrt`, `abs`, `floor`, `ceil`, `sign`.

**Konstanta:** `pi`, `e` (juga `E`), `oo` atau `inf` (tak hingga).

**Variabel yang dipakai per halaman:**

| Variabel | Dipakai pada |
|---|---|
| `x` | Sebagian besar halaman fungsi satu variabel; pada Motion Simulator, `x` berperan sebagai waktu; pada Polar & Parametrik, `x` berperan sebagai sudut atau parameter |
| `t` | FTC Explorer (`f(t)`), Sequence & Series Explorer (`t` sebagai n), ODE Solver (`f(t, y)`) |
| `x` dan `y` | Halaman fungsi dua variabel: Partial Derivative & Gradient, Double Integral Lab, Gradient Descent Lab, Surface & Tangent Plane, Vector Field Explorer |
| `t` dan `y` | ODE Solver |

Memakai variabel lain dari yang diizinkan halaman tersebut akan ditolak (lihat pesan galat di bawah).

**Pesan error merah** muncul bila input tidak dapat diproses. Perbaiki isiannya; aplikasi tidak perlu dimulai ulang.

| Pesan | Arti dan cara memperbaiki |
|---|---|
| Ekspresi kosong. | Kotak belum diisi. |
| Ekspresi mengandung karakter atau kata yang tidak diizinkan. | Ada karakter terlarang (misalnya kurung siku, kurung kurawal, tanda kutip, `;`, `import`, `lambda`) atau ekspresi lebih dari 200 karakter. Hapus bagian tersebut. |
| Tidak dapat membaca ekspresi | Penulisan salah, misalnya kurung tidak seimbang atau nama fungsi tidak dikenal. |
| Ekspresi tidak terdefinisi (mis. pembagian dengan nol). | Hasil penyederhanaan mengandung pembagian dengan nol, misalnya `1/0`. |
| Ekspresi menghasilkan bilangan kompleks. | Ekspresi memuat bilangan imajiner, misalnya `sqrt(-1)`. Dashboard hanya bekerja dengan bilangan real. |
| Pangkat terlalu besar (maksimal 1000). | Pangkat angka melebihi 1000, misalnya `x**5000`. |
| Pangkat bertingkat dengan angka tidak diizinkan. | Pangkat bersusun dengan angka, misalnya `9**9**9`. |
| Hanya variabel x yang diizinkan, ditemukan: ... | Ada variabel lain di luar yang dipakai halaman tersebut. |
| Batas awal harus lebih kecil dari batas akhir. | Selang dibalik atau kedua batas sama. |

## 3. Panduan per halaman

Urutan mengikuti sidebar. Setiap subbagian memuat fungsi halaman, langkah pakai, tangkapan layar, dan satu ide aktivitas kelas. Label yang ditulis tebal sama dengan yang tampil di layar. Bagian setiap halaman memakai ulang kotak fungsi dengan aturan pada bagian 2.

### Function Explorer

#### Python Code

Rujukan: Bab 1.

Menampilkan ekspresi fungsi, turunan, antiturunan, kode `lambdify`, dan grafik. Cocok sebagai halaman pertama untuk mengenal cara kerja dashboard.

1. Isi kotak **f(x) =** (bawaan `sin(x)/x`). Rumus f(x), f'(x), dan integral tampil otomatis.
2. Baca blok kode Python di bawah rumus.
3. Atur **Selang (awal)** dan **Selang (akhir)**; grafik mengikuti.

![Python Code: 02_python_code](gambar/02_python_code.png)

Ide aktivitas: Minta siswa mengganti fungsi dengan polinom dan mencocokkan turunan yang tampil dengan hitungan tangan.

#### Function Explorer

Rujukan: Bab 2, 3, 28.

Menampilkan domain, grafik f dan g, komposisi f(g(x)) dan g(f(x)), serta kandidat invers f.

1. Isi **f(x) =** dan **g(x) =**.
2. Atur **Selang x (awal)** dan **Selang x (akhir)**.
3. Baca domain D_f, kedua grafik, rumus komposisi, dan invers di bagian bawah.

![Function Explorer: 03_function_explorer](gambar/03_function_explorer.png)

![Function Explorer: 03_function_explorer_grafik](gambar/03_function_explorer_grafik.png)

![Function Explorer: 04_function_explorer_sinx](gambar/04_function_explorer_sinx.png)

Ide aktivitas: Bandingkan f(g(x)) dengan g(f(x)) untuk f(x)=x**2 dan g(x)=sin(x); diskusikan mengapa hasilnya berbeda.

#### Parameter Exploration

Rujukan: Bab 3, 4, 11, 27.

Menggeser dan menskalakan fungsi dasar pada bentuk y = a*f(b(x - c)) + d, lengkap dengan rotasi kurva.

1. Pilih **Fungsi dasar** (x**2, sin(x), exp(x), abs(x), 1/x, sqrt(x)).
2. Geser slider **a (skala vertikal)**, **b (skala horizontal)**, **c (geser horizontal)**, dan **d (geser vertikal)**.
3. Geser **Rotasi kurva (derajat)** bila ingin memutar hasil. Kurva putus-putus abu-abu adalah fungsi dasar.

![Parameter Exploration: 05_parameter_exploration](gambar/05_parameter_exploration.png)

![Parameter Exploration: 05_parameter_exploration_grafik](gambar/05_parameter_exploration_grafik.png)

Ide aktivitas: Tantang siswa membuat parabola y = x**2 terbuka ke bawah dengan puncak di (2, 3) hanya dengan slider.

### Calculus Simulator

#### Limit Explorer

Rujukan: Bab 4.

Menghampiri limit dari kiri dan kanan, memakai nilai simbolik dan tabel f(a-h) serta f(a+h).

1. Isi **f(x) =** (bawaan `sin(x)/x`).
2. Isi **Titik a**.
3. Baca nilai limit, limit kiri, dan limit kanan, lalu tabel dengan h = 0,1 sampai 1e-8.

![Limit Explorer: 06_limit_explorer](gambar/06_limit_explorer.png)

![Limit Explorer: 06_limit_explorer_grafik](gambar/06_limit_explorer_grafik.png)

Ide aktivitas: Gunakan 1/x di a = 0 dan bahas mengapa limit kiri dan kanan berbeda.

#### Tangent Line Simulator

Rujukan: Bab 6.

Menunjukkan garis singgung dan garis sekan pada satu titik, sehingga siswa melihat sekan mendekati singgung saat h mengecil.

1. Isi **f(x) =**.
2. Geser slider **x0** untuk memilih titik.
3. Geser **h (sekan)** menuju kecil dan amati kemiringan sekan mendekati kemiringan singgung.

![Tangent Line Simulator: 07_tangent_line](gambar/07_tangent_line.png)

![Tangent Line Simulator: 07_tangent_line_grafik](gambar/07_tangent_line_grafik.png)

Ide aktivitas: Siswa mencatat kemiringan sekan untuk h = 1; 0,5; 0,1; 0,01 dan membandingkannya dengan f'(x0).

#### Function Optimizer

Rujukan: Bab 9.

Mencari titik kritis, menentukan minimum atau maksimum lokal, dan titik belok dalam suatu selang.

1. Isi **f(x) =**.
2. Atur **Selang (awal)** dan **Selang (akhir)**.
3. Baca tabel titik kritis. Titik merah pada grafik adalah titik kritis, titik hijau adalah titik belok.

![Function Optimizer: 08_function_optimizer](gambar/08_function_optimizer.png)

![Function Optimizer: 08_function_optimizer_grafik](gambar/08_function_optimizer_grafik.png)

Ide aktivitas: Beri masalah kotak tanpa tutup, minta siswa memodelkan volume sebagai fungsi satu variabel lalu mencari maksimumnya.

#### Riemann Simulator

Rujukan: Bab 12.

Membandingkan jumlah Riemann dengan nilai integral eksak (quad) beserta galatnya.

1. Isi **f(x) =**, lalu atur **Selang (awal)** dan **Selang (akhir)**.
2. Geser **n (subinterval)**.
3. Pilih **Aturan**: kiri, kanan, tengah, trapesium, atau Simpson.
4. Baca Hampiran, Eksak (quad), dan Galat.

![Riemann Simulator: 09_riemann](gambar/09_riemann.png)

![Riemann Simulator: 09_riemann_grafik](gambar/09_riemann_grafik.png)

Ide aktivitas: Kelompok berbeda memakai aturan berbeda dengan n sama, lalu membandingkan galat.

#### FTC Explorer

Rujukan: Bab 13.

Memperlihatkan fungsi akumulasi A(x) sebagai luas bertanda dan hubungannya dengan Teorema Dasar Kalkulus.

1. Isi **f(t) =** (variabel memakai t).
2. Isi **Titik awal a**.
3. Geser **x**; daerah berarsir dan nilai **A(x) numerik** berubah.

![FTC Explorer: 10_ftc_explorer](gambar/10_ftc_explorer.png)

![FTC Explorer: 10_ftc_explorer_grafik](gambar/10_ftc_explorer_grafik.png)

Ide aktivitas: Siswa menebak tanda A(x) sebelum menggeser x, lalu memeriksa hasilnya.

#### Area Between Curves

Rujukan: Bab 15.1.

Menghitung luas daerah di antara dua kurva dan menampilkan titik potongnya.

1. Isi **f(x) =** dan **g(x) =**.
2. Baca titik potong; batas bawah dan atas terisi otomatis.
3. Ubah **Batas bawah** dan **Batas atas** bila perlu (batas bawah harus lebih kecil).
4. Baca **Luas sebenarnya** dan **Luas bertanda**.

![Area Between Curves: 11_area_between_curves](gambar/11_area_between_curves.png)

![Area Between Curves: 11_area_between_curves_grafik](gambar/11_area_between_curves_grafik.png)

Ide aktivitas: Minta siswa menjelaskan mengapa luas sebenarnya dan luas bertanda dapat berbeda.

#### Arc Length Lab

Rujukan: Bab 15.3.

Menghampiri panjang busur dengan poligon n ruas dan membandingkannya dengan hasil integral.

1. Isi **f(x) =**, lalu atur **Selang (awal)** dan **Selang (akhir)**.
2. Geser **Banyak ruas n**.
3. Bandingkan **Panjang poligon**, **Panjang integral**, dan **Galat**.

![Arc Length Lab: 12_arc_length](gambar/12_arc_length.png)

![Arc Length Lab: 12_arc_length_grafik](gambar/12_arc_length_grafik.png)

Ide aktivitas: Cari n terkecil agar galat di bawah 0,01.

#### Sequence & Series Explorer

Rujukan: Bab 18.

Menggambar suku barisan dan jumlah parsialnya untuk melihat kekonvergenan deret.

1. Isi **a_n (variabel t sebagai n) =** (bawaan `1/t**2`).
2. Geser **N**.
3. Amati grafik a_n dan S_N, serta nilai S_N.

![Sequence & Series Explorer: 13_sequence_series](gambar/13_sequence_series.png)

![Sequence & Series Explorer: 13_sequence_series_grafik](gambar/13_sequence_series_grafik.png)

Ide aktivitas: Bandingkan 1/t dengan 1/t**2: mana yang jumlah parsialnya tampak berhenti naik?

#### Taylor Series Approximation

Rujukan: Bab 19.

Membandingkan fungsi dengan polinom Taylor derajat n di sekitar titik x0.

1. Isi **f(x) =** (bawaan `exp(x)`).
2. Isi **Pusat x0**.
3. Geser **Derajat n** dan amati P_n mendekati f.

![Taylor Series Approximation: 14_taylor](gambar/14_taylor.png)

![Taylor Series Approximation: 14_taylor_grafik](gambar/14_taylor_grafik.png)

Ide aktivitas: Siswa mencari derajat terkecil yang membuat sin(x) dan polinomnya hampir berimpit pada [-3, 3].

#### Partial Derivative & Gradient

Rujukan: Bab 21, 22.

Menampilkan turunan parsial, vektor gradien di satu titik, dan kontur fungsi dua variabel.

1. Isi **f(x,y) =**.
2. Geser **x0** dan **y0**.
3. Baca f_x, f_y, gradien, dan normanya. Panah merah pada kontur adalah gradien.

![Partial Derivative & Gradient: 15_partial_gradient](gambar/15_partial_gradient.png)

![Partial Derivative & Gradient: 15_partial_gradient_grafik](gambar/15_partial_gradient_grafik.png)

Ide aktivitas: Tanyakan arah panah gradien terhadap garis kontur dan mengapa demikian.

#### Double Integral Lab

Rujukan: Bab 23.

Menghitung integral lipat dua pada persegi panjang dengan tiga cara: simbolik, trapesium kisi, dan Monte Carlo.

1. Isi **f(x,y) =**.
2. Atur **x (awal)**, **x (akhir)**, **y (awal)**, dan **y (akhir)**.
3. Geser **Sampel Monte Carlo**.
4. Bandingkan tabel nilai ketiga metode.

![Double Integral Lab: 16_double_integral](gambar/16_double_integral.png)

Ide aktivitas: Naikkan jumlah sampel dan amati Monte Carlo mendekati nilai simbolik.

#### ODE Solver

Rujukan: Bab 25.

Menyelesaikan y' = f(t, y) dengan Euler dan RK4, dibandingkan dengan solusi referensi.

1. Isi **y' = f(t, y)** (bawaan `-2*y + t`).
2. Isi **y(0)** dan **T akhir**.
3. Geser **Langkah n**.
4. Baca galat akhir Euler dan RK4.

![ODE Solver: 17_ode_solver](gambar/17_ode_solver.png)

![ODE Solver: 17_ode_solver_grafik](gambar/17_ode_solver_grafik.png)

Ide aktivitas: Kurangi n sampai Euler menyimpang, lalu lihat apakah RK4 masih bertahan.

### Numerical Laboratory

#### Root Finder

Rujukan: Bab 5, 10.

Mencari akar f(x) = 0 dengan bisection, Newton, atau secant, lengkap dengan tabel iterasi.

1. Isi **f(x) =**, **Selang (awal)**, dan **Selang (akhir)**.
2. Pilih **Metode**: Bisection, Newton, atau Secant.
3. Atur **Toleransi**.
4. Baca tabel iterasi, akar hampiran, dan grafik log10 lebar.

![Root Finder: 18_root_finder](gambar/18_root_finder.png)

![Root Finder: 18_root_finder_iterasi](gambar/18_root_finder_iterasi.png)

Ide aktivitas: Bandingkan jumlah iterasi ketiga metode untuk fungsi yang sama.

#### Galat Beda Hingga

Rujukan: Bab 6.

Membandingkan galat beda maju, mundur, dan pusat terhadap turunan eksak untuk berbagai h.

1. Isi **f(x) =**.
2. Isi **x0**.
3. Baca grafik log-log galat terhadap h dan tabelnya.

![Galat Beda Hingga: 19_galat_beda_hingga](gambar/19_galat_beda_hingga.png)

![Galat Beda Hingga: 19_galat_beda_hingga_grafik](gambar/19_galat_beda_hingga_grafik.png)

Ide aktivitas: Tanyakan mengapa galat justru naik kembali untuk h yang sangat kecil.

#### Integration Lab

Rujukan: Bab 16, 15.3.

Membandingkan galat aturan kiri, tengah, trapesium, Simpson terhadap nilai referensi quad.

1. Isi **f(x) =** (bawaan `exp(-x**2)`).
2. Atur **Selang (awal)** dan **Selang (akhir)**.
3. Baca grafik galat terhadap n dan tabel galat.

![Integration Lab: 20_integration_lab](gambar/20_integration_lab.png)

![Integration Lab: 20_integration_lab_grafik](gambar/20_integration_lab_grafik.png)

Ide aktivitas: Siswa menentukan aturan paling akurat untuk n = 16 dan menjelaskan alasannya.

#### Euler vs RK4

Rujukan: Bab 25.

Membandingkan orde konvergensi Euler dan RK4 pada y' = -y, y(0) = 1.

1. Ubah **T** bila perlu.
2. Baca grafik galat terhadap h dan kemiringan masing-masing metode.

![Euler vs RK4: 21_euler_rk4](gambar/21_euler_rk4.png)

![Euler vs RK4: 21_euler_rk4_grafik](gambar/21_euler_rk4_grafik.png)

Ide aktivitas: Minta siswa menafsirkan kemiringan sekitar 1 dan 4 sebagai orde metode.

### Real-Life Applications

#### Motion Simulator

Rujukan: Bab 8.

Menurunkan posisi menjadi kecepatan, percepatan, dan jerk, serta mencari titik berbalik.

1. Isi **s(t) dalam x (x sebagai waktu) =**.
2. Atur **Waktu (awal)** dan **Waktu (akhir)**.
3. Baca titik berbalik dan tiga grafik posisi, kecepatan, percepatan.

![Motion Simulator: 22_motion_simulator](gambar/22_motion_simulator.png)

![Motion Simulator: 22_motion_simulator_grafik](gambar/22_motion_simulator_grafik.png)

Ide aktivitas: Ceritakan gerak sebuah benda dari grafik kecepatan saja.

#### Gradient Descent Lab

Rujukan: Bab 11, 22, 28.

Menjalankan penurunan gradien pada f(x,y) dan menampilkan lintasannya di atas kontur.

1. Isi **f(x,y) =**.
2. Atur **Laju belajar** dan **Iterasi**.
3. Isi **x0** dan **y0**.
4. Amati lintasan merah dan titik akhir.

![Gradient Descent Lab: 23_gradient_descent](gambar/23_gradient_descent.png)

![Gradient Descent Lab: 23_gradient_descent_grafik](gambar/23_gradient_descent_grafik.png)

Ide aktivitas: Naikkan laju belajar sampai muncul pesan divergen, lalu diskusikan penyebabnya.

#### Probability Lab

Rujukan: Bab 17.

Menghitung peluang normal sebagai luas di bawah kurva kerapatan dan membandingkannya dengan simulasi Monte Carlo.

1. Geser **mu** dan **sigma**.
2. Atur **Batas peluang** (awal dan akhir).
3. Geser **Sampel**.
4. Bandingkan nilai integral dan Monte Carlo.

![Probability Lab: 24_probability_lab](gambar/24_probability_lab.png)

![Probability Lab: 24_probability_lab_grafik](gambar/24_probability_lab_grafik.png)

Ide aktivitas: Perkirakan peluang satu simpangan baku dari rata-rata sebelum menjalankannya.

#### Population, Logistic & SIR

Rujukan: Bab 25, 29.

Memodelkan pertumbuhan logistik dan penyebaran penyakit SIR.

1. Pilih **Model**: Logistik atau SIR.
2. Logistik: atur **r**, **K**, **P0**, **T**. SIR: atur **beta**, **gamma**, **I0**, **T**.
3. Untuk SIR, baca nilai R0.

![Population, Logistic & SIR: 25_population_sir](gambar/25_population_sir.png)

![Population, Logistic & SIR: 25_population_sir_grafik](gambar/25_population_sir_grafik.png)

Ide aktivitas: Cari beta dan gamma yang membuat wabah tidak menyebar (R0 kurang dari 1).

#### Projectile

Rujukan: Bab 26, 29.

Menggambar lintasan proyektil dengan atau tanpa hambatan udara.

1. Geser **v0 (m/s)** dan **Sudut (derajat)**.
2. Centang **Hambatan udara** lalu atur **Koefisien k** bila perlu.
3. Baca Jangkauan dan Tinggi maks.

![Projectile: 26_projectile](gambar/26_projectile.png)

![Projectile: 26_projectile_grafik](gambar/26_projectile_grafik.png)

Ide aktivitas: Cari sudut yang memberi jangkauan terjauh tanpa hambatan, lalu uji dengan hambatan.

### Interactive Visualization

#### Batik Generator

Rujukan: Bab 15.1, 20.

Membuat motif mirip batik dari kurva mawar polar berlapis.

1. Geser **Simetri k**, **Amplitudo**, dan **Lapisan**.
2. Pilih **Palet** warna.

![Batik Generator: 27_batik](gambar/27_batik.png)

![Batik Generator: 27_batik_grafik](gambar/27_batik_grafik.png)

Ide aktivitas: Setiap kelompok membuat motif sendiri, lalu menjelaskan peran k pada simetrinya.

#### Polar & Parametrik

Rujukan: Bab 20, 24.

Menggambar kurva polar r(t) atau kurva parametrik x(t), y(t).

1. Pilih **Mode**: Polar r(t) atau Parametrik x(t), y(t).
2. Geser **Rentang t (x pi)**.
3. Ketik rumus di kotak **r(x) dengan x sebagai sudut** (bawaan `1 + 2*cos(3*x)`). Pada mode Parametrik, isi rumus x(t) dan y(t) dengan x sebagai parameter.

![Polar & Parametrik: 28_polar_parametrik](gambar/28_polar_parametrik.png)

![Polar & Parametrik: 28_polar_parametrik_grafik](gambar/28_polar_parametrik_grafik.png)

Ide aktivitas: Ubah 3 menjadi 5 pada `1 + 2*cos(3*x)` dan amati jumlah kelopaknya.

#### Solid of Revolution (3D)

Rujukan: Bab 15.2.

Menampilkan benda putar 3D mengelilingi sumbu x beserta volume metode cakram.

1. Isi **r(x) =** (bawaan `sqrt(x)`).
2. Atur **Selang (awal)** dan **Selang (akhir)** (bawaan 0 dan 4).
3. Putar gambar 3D dengan mouse; baca **Volume (cakram)**.

![Solid of Revolution (3D): 29_solid_revolution](gambar/29_solid_revolution.png)

![Solid of Revolution (3D): 29_solid_revolution_grafik](gambar/29_solid_revolution_grafik.png)

Ide aktivitas: Hitung volume kerucut dari r(x) = x, lalu cocokkan dengan rumus 1/3 pi r^2 t.

#### Surface & Tangent Plane

Rujukan: Bab 21.

Menampilkan permukaan z = f(x,y) dan bidang singgung di titik (x0, y0).

1. Isi **f(x,y) =** (bawaan `sin(x)*cos(y)`).
2. Geser **x0** dan **y0**.
3. Putar permukaan dengan mouse.

![Surface & Tangent Plane: 30_surface_tangent_plane](gambar/30_surface_tangent_plane.png)

![Surface & Tangent Plane: 30_surface_tangent_plane_grafik](gambar/30_surface_tangent_plane_grafik.png)

Ide aktivitas: Geser titik ke puncak atau lembah dan amati bidang singgung mendatar.

#### Vector Field Explorer

Rujukan: Bab 24.

Menggambar medan vektor F = (P, Q) beserta divergensi dan curl.

1. Isi **P(x,y) =** dan **Q(x,y) =** (bawaan `-y` dan `x`).
2. Baca divergensi dan curl, lalu amati panah medan.

![Vector Field Explorer: 31_vector_field](gambar/31_vector_field.png)

![Vector Field Explorer: 31_vector_field_grafik](gambar/31_vector_field_grafik.png)

Ide aktivitas: Bandingkan medan (-y, x) dengan (x, y) dan tafsirkan curl serta divergensinya.

### Belajar

#### Learning Feedback

Rujukan: Bab 7, 27.

Memeriksa jawaban turunan yang diketik siswa secara simbolik.

1. Isi **f(x) =** (bawaan `x**3*sin(x)`).
2. Ketik turunannya di **Jawaban f'(x) Anda**.
3. Baca umpan balik: Benar, atau petunjuk bila belum tepat.

![Learning Feedback: 32_learning_feedback](gambar/32_learning_feedback.png)

Ide aktivitas: Siswa saling memberi soal dan memeriksa jawaban teman memakai halaman ini.

#### Worked Examples

Rujukan: Bab 14.1.

Mencari antiturunan, memverifikasinya dengan turunan, dan menyarankan kandidat substitusi u.

1. Isi **Integran =** (bawaan `2*x*cos(x**2)`).
2. Baca antiturunan, hasil verifikasi, dan kandidat substitusi.

![Worked Examples: 33_worked_examples](gambar/33_worked_examples.png)

Ide aktivitas: Pilih kandidat u dari daftar dan lakukan substitusi dengan tangan.

#### Practice and Quiz

Rujukan: Bab 27, 30.

Kuis pilihan ganda tiga soal dengan skor.

1. Pilih satu jawaban pada tiap soal.
2. Baca umpan balik Benar atau Salah dan **Skor** di bawah.

![Practice and Quiz: 34_practice_quiz](gambar/34_practice_quiz.png)

Ide aktivitas: Jadikan pemanasan di awal pertemuan.

## 4. Masalah umum

- **Halaman lambat atau "tidur" saat pertama dibuka.** Aplikasi yang lama tidak dipakai dapat berhenti sementara. Bila muncul layar yang meminta membangunkan aplikasi, klik tombolnya dan tunggu beberapa saat sampai halaman termuat.
- **Grafik kosong atau terpotong.** Biasanya selang x berada di luar domain fungsi, misalnya `sqrt(x)` pada selang negatif atau `ln(x)` pada x <= 0. Geser selang ke daerah yang fungsinya terdefinisi. Fungsi seperti `1/x` juga tampak terputus di sekitar titik tak terdefinisi.
- **Input ditolak.** Baca pesan merah dan cocokkan dengan tabel pada bagian 2. Penyebab tersering: variabel salah, karakter terlarang, pangkat lebih dari 1000, atau batas awal tidak lebih kecil dari batas akhir.
- **Tampilan 3D** (Solid of Revolution dan Surface & Tangent Plane) dapat diputar dengan menyeret mouse, diperbesar dengan scroll, dan digeser dengan klik kanan sambil menyeret.
- **Perubahan tidak tampil.** Segarkan halaman peramban (F5). Nilai kontrol akan kembali ke nilai awal.
