# Aplikasi Navigasi Multi Lokasi

Proyek 2 mata kuliah **Struktur Data dan Analisa Algoritma (EC234303)**

| | |
|---|---|
| Nama | Nabil Mirza Razaqan |
| NRP | 5024251119 |
| Bentuk | Aplikasi desktop (Python + Tkinter) |
| Peta | OpenStreetMap (pustaka `tkintermapview`) |

Aplikasi ini mirip fitur multi tujuan di Grab atau Gojek. Ada satu kurir, satu **titik jemput**, dan beberapa **titik antar**. Pengguna memilih titik-titik itu langsung di peta, lalu aplikasi menjawab dua pertanyaan: **lewat jalan mana**, dan **titik mana yang didatangi lebih dulu**.

---

## Simulasi

![Simulasi dua mode rute](gambar/simulasi.gif)

Pada simulasi di atas, kurir menjemput di **Kampus ITS** dan harus mengantar ke 4 tempat yang diklik dengan urutan: Ubaya, Kampus C Unair, Univ. Hang Tuah, Galaxy Mall.

- **Sesuai Urutan** (ungu) mengikuti urutan klik tersebut, sehingga kurir bolak-balik dari ujung selatan ke ujung utara. Totalnya **18,26 km**.
- **Otomatis (Greedy)** (oranye) selalu memilih tujuan terdekat dari posisi sekarang. Totalnya **12,00 km**.

<!-- Rekaman layar aplikasi asli bisa ditaruh di gambar/demo_aplikasi.gif lalu tampilkan di sini -->

---

## Fitur

1. Memilih 1 titik jemput dan minimal 2 titik antar dengan klik marker di peta.
2. Mode **Sesuai Urutan**: titik antar dikunjungi sesuai urutan klik (garis biru).
3. Mode **Otomatis (Greedy)**: urutan klik diabaikan, kurir selalu menuju titik antar terdekat dari posisinya sekarang (garis hijau).
4. Untuk kedua mode, aplikasi menampilkan garis rute di peta, urutan kunjungan (nomor di marker), jarak tiap ruas, dan jarak total (di kotak hasil sebelah kanan).
5. `coba_terminal.py` untuk menguji algoritma tanpa peta.

---

## Cara Menjalankan

1. Pasang **Python 3.10 atau lebih baru**. Tkinter sudah ikut di installer resmi python.org. Kalau Python dipasang lewat Homebrew di macOS, tambahkan dengan `brew install python-tk`.
2. Pasang pustaka yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi (butuh internet untuk memuat gambar peta):
   ```bash
   python app.py
   ```
4. Opsional:
   ```bash
   python coba_terminal.py   # uji algoritma di terminal
   python buat_animasi.py    # buat ulang gambar/graf.png dan gambar/simulasi.gif
   ```

## Cara Memakai

1. Klik satu marker di peta sebagai **titik jemput** (tulisannya berubah jadi "JEMPUT: ...").
2. Klik minimal 2 marker lain sebagai **titik antar** (diberi nomor sesuai urutan klik).
3. Tekan **Sesuai Urutan** atau **Otomatis (Greedy)**. Rute muncul di peta dan rinciannya di kotak kanan.
4. Tekan **Reset** untuk mulai dari awal.

---

## Struktur Folder

| File | Isi |
|---|---|
| `app.py` | Tampilan aplikasi: tombol, peta, marker, kotak hasil |
| `data_peta.py` | Data 10 tempat (koordinat) dan 13 jalan yang menghubungkannya |
| `graf.py` | Rumus jarak (haversine), pembuatan graf, algoritma Dijkstra, penyusun jalur |
| `algoritma.py` | Mode Sesuai Urutan dan mode Greedy |
| `coba_terminal.py` | Menguji algoritma lewat terminal |
| `buat_animasi.py` | Membuat gambar graf dan GIF simulasi untuk README |
| `gambar/` | `graf.png` dan `simulasi.gif` |

---

## Cara Kerja

### 1. Graph: peta disimpan sebagai graf

Setiap tempat adalah **simpul (vertex)** dan setiap jalan adalah **sisi (edge)** dua arah. Bobot sisi adalah jarak antara dua tempat dalam km, dihitung dari koordinat dengan **rumus haversine** (jarak di permukaan bumi).

![Graf jalan](gambar/graf.png)

Graf disimpan sebagai **adjacency list** memakai dictionary. Kuncinya nama tempat, isinya daftar `[tetangga, jarak]`:

```python
graf = {
    "Kampus ITS": [["Galaxy Mall", 1.56], ["PENS", 0.57], ["Univ. Hang Tuah", 1.3], ["Univ. Narotama", 2.09]],
    "PENS":       [["Kampus C Unair", 1.44], ["Kampus ITS", 0.57], ["Pakuwon City Mall", 1.07]],
    ...
}
```

Adjacency list dipilih karena hemat memori untuk graf yang jarang (10 simpul, 13 sisi) dan mudah untuk mengambil semua tetangga satu tempat.

### 2. Dijkstra: jalan terpendek antar dua titik

Tidak semua tempat terhubung langsung. Contohnya Kampus ITS ke Ubaya harus lewat tempat lain. Karena itu, untuk setiap perpindahan kurir (satu ruas), aplikasi memakai **algoritma Dijkstra**:

1. Jarak titik awal = 0, jarak titik lain = tak hingga (`999999`).
2. Ambil titik yang belum dikunjungi dengan jarak terkecil, tandai sudah dikunjungi.
3. Untuk setiap tetangganya, kalau `jarak sekarang + bobot` lebih kecil dari jarak lama, perbarui jaraknya dan catat titik sebelumnya.
4. Ulangi sampai semua titik dikunjungi.
5. Jalur dibentuk dengan berjalan mundur dari tujuan memakai catatan "titik sebelumnya" (`ambil_jalur`).

Contoh hasil Dijkstra dari Kampus ITS: PENS 0,57 km, Univ. Hang Tuah 1,30 km, Galaxy Mall 1,56 km, ..., Ubaya 5,37 km (lewat Univ. Hang Tuah).

### 3. Mode Sesuai Urutan

```
posisi = titik jemput
untuk setiap tujuan dalam urutan klik:
    jalur, jarak = Dijkstra(posisi, tujuan)
    simpan ruas (posisi -> tujuan)
    posisi = tujuan
```

### 4. Mode Otomatis (Greedy)

```
posisi = titik jemput
sisa = semua titik antar
selama sisa belum kosong:
    hitung Dijkstra dari posisi
    tujuan = titik di sisa dengan jarak terkecil   <- pilihan greedy
    simpan ruas (posisi -> tujuan)
    hapus tujuan dari sisa
    posisi = tujuan
```

Disebut **greedy** karena di setiap langkah aplikasi mengambil pilihan yang terlihat paling baik saat itu (tujuan terdekat) tanpa memikirkan langkah-langkah berikutnya.

### 5. Contoh Hasil

Jemput **Kampus ITS**, antar (urutan klik): Ubaya, Kampus C Unair, Univ. Hang Tuah, Galaxy Mall.

| Ruas | Sesuai Urutan | Jarak | Greedy | Jarak |
|---|---|---|---|---|
| 1 | Kampus ITS → Ubaya | 5,37 km | Kampus ITS → Univ. Hang Tuah | 1,30 km |
| 2 | Ubaya → Kampus C Unair | 6,72 km | Univ. Hang Tuah → Galaxy Mall | 2,86 km |
| 3 | Kampus C Unair → Univ. Hang Tuah | 3,31 km | Galaxy Mall → Kampus C Unair | 1,12 km |
| 4 | Univ. Hang Tuah → Galaxy Mall | 2,86 km | Kampus C Unair → Ubaya | 6,72 km |
| | **Total** | **18,26 km** | **Total** | **12,00 km** |

### 6. Greedy Tidak Selalu Optimal

Greedy cepat, tetapi tidak menjamin rute terpendek. Contoh: jemput **Galaxy Mall**, antar Kampus ITS, Univ. Narotama, Unitomo, Ubaya.

- **Greedy**: Univ. Narotama (1,44) → Unitomo (1,76) → Ubaya (2,40) → Kampus ITS (5,37) = **10,97 km**. Greedy memilih Univ. Narotama karena 1,44 km sedikit lebih dekat dari Kampus ITS (1,56 km). Akibatnya kurir terbawa ke selatan dan harus kembali jauh ke Kampus ITS di akhir.
- **Urutan terbaik** (dicek dari semua 24 kemungkinan urutan): Kampus ITS → Univ. Narotama → Unitomo → Ubaya = **7,81 km**.

Kasus ini bisa dicoba langsung: pilih Galaxy Mall sebagai jemput, klik Kampus ITS, Univ. Narotama, Unitomo, Ubaya, lalu tekan **Sesuai Urutan** (7,81 km) dan **Otomatis (Greedy)** (10,97 km) bergantian.

Mencari urutan terbaik dengan mencoba semua kemungkinan butuh `k!` percobaan (k = jumlah titik antar), sehingga cepat membengkak. Greedy jauh lebih ringan, dengan risiko hasilnya tidak selalu paling pendek.

### 7. Kompleksitas

V = jumlah tempat (10), E = jumlah jalan (13), k = jumlah titik antar (maksimal 5).

| Bagian | Waktu | Penjelasan |
|---|---|---|
| Buat graf | O(V + E) | Satu kali di awal |
| Dijkstra (versi array) | O(V² + E) | V putaran, tiap putaran mencari minimum dari V titik |
| Sesuai Urutan | O(k · (V² + E)) | Dijkstra sekali untuk setiap ruas |
| Greedy | O(k · (V² + E) + k²) | Dijkstra sekali per langkah, ditambah memilih minimum dari sisa tujuan |
| Coba semua urutan (pembanding) | O(k! · k · (V² + E)) | Tidak dipakai di aplikasi |

Memori yang dipakai O(V + E) untuk adjacency list dan dictionary jarak.

---

## Data Lokasi

| Tempat | Lintang | Bujur | Sumber koordinat |
|---|---|---|---|
| Kampus C Unair | -7.26630 | 112.78600 | OpenStreetMap |
| Galaxy Mall | -7.27551 | 112.78200 | trek.zone |
| PENS | -7.27661 | 112.79386 | Wikipedia |
| Pakuwon City Mall | -7.27656 | 112.80357 | Wikipedia |
| Kampus ITS | -7.28167 | 112.79472 | Wikipedia |
| Asrama Haji | -7.28389 | 112.77861 | Wikimapia |
| Univ. Narotama | -7.28734 | 112.77663 | Wikipedia |
| Univ. Hang Tuah | -7.29330 | 112.79350 | OpenStreetMap |
| Unitomo | -7.29840 | 112.76520 | OpenStreetMap |
| Ubaya | -7.31980 | 112.76811 | Wikipedia |

Catatan: sambungan jalan antar tempat dipilih manual mengikuti jalan utama di sekitarnya (MERR, Jl. Arief Rahman Hakim, Jl. Raya ITS, Jl. Semolowaru). Bobot sisi adalah **jarak garis lurus** antara dua tempat yang terhubung, jadi jarak berkendara sebenarnya sedikit lebih panjang. Data bisa diganti di `data_peta.py`.

## Batasan dan Pengembangan

1. Jarak memakai garis lurus. Bisa dikembangkan memakai layanan rute jalan sungguhan seperti OSRM.
2. Titik yang bisa dipilih hanya 10 tempat yang ada di graf, bukan sembarang titik di peta.
3. Greedy tidak selalu optimal (lihat bagian 6).
