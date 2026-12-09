# Aplikasi Navigasi Multi Lokasi

Proyek 2 Struktur Data dan Analisa Algoritma (EC234303)
Nama: Nabil Mirza Razaqan
NRP: 5024251119

## Penjelasan

Aplikasi ini mirip fitur multi tujuan di Grab atau Gojek. Pengguna memilih satu titik jemput dan beberapa titik antar di peta, lalu aplikasi menampilkan rute yang dilewati beserta urutan kunjungannya.

Ada dua mode:

1. Sesuai Urutan: titik antar dikunjungi sesuai urutan klik.
2. Otomatis (Greedy): kurir selalu pergi ke titik antar yang paling dekat dari posisinya sekarang.

Untuk kedua mode, aplikasi menampilkan garis rute di peta, urutan kunjungan, jarak tiap ruas, dan jarak total.

Dibuat dengan Python, Tkinter, dan tkintermapview (peta OpenStreetMap).

## Simulasi

![Simulasi](gambar/simulasi.gif)

Contoh: jemput di Kampus ITS, lalu antar ke Ubaya, Kampus C Unair, Univ. Hang Tuah, dan Galaxy Mall (sesuai urutan klik).

- Sesuai Urutan: total 18,26 km
- Greedy: total 12,00 km

## Cara Menjalankan

1. Pasang Python 3.10 atau lebih baru.
2. Pasang library:

```
pip install -r requirements.txt
```

3. Jalankan (butuh internet untuk memuat peta):

```
python app.py
```

## Cara Memakai

1. Klik satu marker di peta sebagai titik jemput.
2. Klik minimal dua marker lain sebagai titik antar.
3. Tekan tombol Sesuai Urutan atau Otomatis (Greedy).
4. Rute muncul di peta dan rinciannya di kotak sebelah kanan.
5. Tekan Reset untuk mengulang dari awal.

## File

- app.py: tampilan aplikasi (tombol, peta, kotak hasil)
- data_peta.py: data 10 tempat beserta koordinat dan 13 jalan antar tempat
- graf.py: pembuatan graf, rumus jarak, dan algoritma Dijkstra
- algoritma.py: mode Sesuai Urutan dan mode Greedy
- coba_terminal.py: uji algoritma di terminal tanpa peta
- buat_animasi.py: pembuat gambar simulasi untuk README

## Cara Kerja

Peta disimpan sebagai graf. Setiap tempat adalah simpul dan setiap jalan adalah sisi dua arah. Bobot sisi adalah jarak antar dua tempat dalam km, dihitung dari koordinat dengan rumus haversine. Graf disimpan sebagai adjacency list memakai dictionary, yaitu nama tempat berisi daftar tetangga dan jaraknya.

Tidak semua tempat terhubung langsung, jadi jarak antar dua titik dihitung dengan algoritma Dijkstra. Caranya:

1. Jarak titik awal diberi 0, jarak titik lain diberi angka sangat besar.
2. Ambil titik yang belum dikunjungi dengan jarak terkecil.
3. Untuk setiap tetangganya, kalau jaraknya bisa diperpendek lewat titik ini, jaraknya diperbarui dan titik sebelumnya dicatat.
4. Ulangi sampai semua titik dikunjungi.
5. Jalur diambil dengan berjalan mundur dari tujuan memakai catatan titik sebelumnya.

Mode Sesuai Urutan menjalankan Dijkstra dari posisi sekarang ke tujuan berikutnya sesuai urutan klik, sampai semua tujuan selesai.

Mode Greedy menjalankan Dijkstra dari posisi sekarang, lalu memilih tujuan yang tersisa dengan jarak paling kecil. Langkah itu diulang sampai semua tujuan selesai.

## Greedy Tidak Selalu Terbaik

Greedy hanya melihat tujuan terdekat saat ini, jadi hasilnya belum tentu paling pendek. Contoh: jemput di Galaxy Mall, antar ke Kampus ITS, Univ. Narotama, Unitomo, dan Ubaya.

- Greedy: 10,97 km
- Urutan terbaik: 7,81 km (Kampus ITS, Univ. Narotama, Unitomo, Ubaya)

Greedy memilih Univ. Narotama dulu karena sedikit lebih dekat (1,44 km dibanding 1,56 km ke Kampus ITS), sehingga di akhir kurir harus kembali jauh ke Kampus ITS.

## Kompleksitas

V adalah jumlah tempat, E jumlah jalan, dan k jumlah titik antar.

- Dijkstra (versi array): O(V² + E)
- Sesuai Urutan: O(k × (V² + E)), karena Dijkstra dijalankan sekali per ruas
- Greedy: O(k × (V² + E) + k²), karena Dijkstra dijalankan sekali per langkah, ditambah mencari jarak minimum dari tujuan yang tersisa
- Memori: O(V + E)

## Catatan

- Jarak memakai garis lurus antar dua tempat, jadi jarak berkendara sebenarnya sedikit lebih panjang.
- Titik yang bisa dipilih hanya 10 tempat yang ada di data, bukan sembarang titik di peta.
- Sambungan jalan antar tempat dipilih manual mengikuti jalan utama. Data bisa diubah di data_peta.py.
