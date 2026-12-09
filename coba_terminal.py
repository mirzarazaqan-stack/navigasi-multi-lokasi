# coba_terminal.py
# Uji algoritma tanpa tampilan peta

from data_peta import daftar_tempat, daftar_jalan
from graf import buat_graf, dijkstra
from algoritma import rute_sesuai_urutan, rute_greedy, hitung_total


# cetak hasil satu mode
def cetak_rute(judul, daftar_ruas):
    print("=== " + judul + " ===")
    nomor = 1
    for ruas in daftar_ruas:
        jalur_teks = " -> ".join(ruas["jalur"])
        print(f"{nomor}. {ruas['dari']} -> {ruas['ke']} : {ruas['jarak']:.2f} km")
        print(f"   lewat: {jalur_teks}")
        nomor = nomor + 1
    print(f"Total: {hitung_total(daftar_ruas):.2f} km")
    print()


graf = buat_graf(daftar_tempat, daftar_jalan)

# tampilkan adjacency list
print("=== GRAF (adjacency list) ===")
for tempat in graf:
    print(tempat, ":", graf[tempat])
print()

# contoh Dijkstra
jarak, sebelum = dijkstra(graf, "Kampus ITS")
print("=== Dijkstra dari Kampus ITS ===")
for tempat in jarak:
    print(f"{tempat:20} {jarak[tempat]:.2f} km")
print()

# contoh pesanan
titik_jemput = "Kampus ITS"
daftar_antar = ["Ubaya", "Kampus C Unair", "Univ. Hang Tuah", "Galaxy Mall"]
print("Jemput :", titik_jemput)
print("Antar  :", daftar_antar)
print()

cetak_rute("SESUAI URUTAN", rute_sesuai_urutan(graf, titik_jemput, daftar_antar))
cetak_rute("OTOMATIS (GREEDY)", rute_greedy(graf, titik_jemput, daftar_antar))
