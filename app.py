# app.py
# Aplikasi navigasi multi lokasi
# jalankan: python app.py

import tkinter
import tkintermapview

from data_peta import daftar_tempat, daftar_jalan
from graf import buat_graf
from algoritma import rute_sesuai_urutan, rute_greedy, hitung_total

graf = buat_graf(daftar_tempat, daftar_jalan)

titik_jemput = None
daftar_antar = []
semua_marker = {}
garis_rute = []


# saat marker diklik
def klik_tempat(marker):
    global titik_jemput
    nama = marker.data

    # sudah dipilih
    if nama == titik_jemput or nama in daftar_antar:
        label_info.config(text=nama + " sudah dipilih")
        return

    if titik_jemput == None:
        # klik pertama = jemput
        titik_jemput = nama
        marker.set_text("JEMPUT: " + nama)
        label_info.config(text="Sekarang klik titik antar (minimal 2)")
    else:
        # klik berikutnya = antar
        daftar_antar.append(nama)
        marker.set_text(str(len(daftar_antar)) + ". " + nama)
        label_info.config(text="Jumlah titik antar: " + str(len(daftar_antar)))


# hapus garis rute lama
def hapus_garis():
    for garis in garis_rute:
        garis.delete()
    garis_rute.clear()


# tampilkan hasil rute
def tampilkan(judul, daftar_ruas, warna):
    hapus_garis()
    kotak_hasil.delete("1.0", "end")
    kotak_hasil.insert("end", judul + "\n\n")

    nomor = 1
    for ruas in daftar_ruas:
        # garis di peta
        koordinat = []
        for nama in ruas["jalur"]:
            koordinat.append(daftar_tempat[nama])
        garis = peta.set_path(koordinat, color=warna, width=5)
        garis_rute.append(garis)

        # nomor kunjungan
        semua_marker[ruas["ke"]].set_text(str(nomor) + ". " + ruas["ke"])

        # tulis jarak ruas
        kotak_hasil.insert("end", str(nomor) + ". " + ruas["dari"] + " -> " + ruas["ke"] + "\n")
        kotak_hasil.insert("end", "   jarak = " + str(ruas["jarak"]) + " km\n")
        kotak_hasil.insert("end", "   lewat: " + " -> ".join(ruas["jalur"]) + "\n")
        nomor = nomor + 1

    kotak_hasil.insert("end", "\nTotal = " + str(hitung_total(daftar_ruas)) + " km")


# cek pilihan
def sudah_lengkap():
    if titik_jemput == None or len(daftar_antar) < 2:
        label_info.config(text="Pilih 1 titik jemput dan minimal 2 titik antar dulu!")
        return False
    return True


# tombol sesuai urutan
def tombol_urutan():
    if sudah_lengkap():
        hasil = rute_sesuai_urutan(graf, titik_jemput, daftar_antar)
        tampilkan("SESUAI URUTAN", hasil, "blue")


# tombol greedy
def tombol_greedy():
    if sudah_lengkap():
        hasil = rute_greedy(graf, titik_jemput, daftar_antar)
        tampilkan("OTOMATIS (GREEDY)", hasil, "green")


# tombol reset
def tombol_reset():
    global titik_jemput
    titik_jemput = None
    daftar_antar.clear()
    hapus_garis()
    kotak_hasil.delete("1.0", "end")
    for nama in semua_marker:
        semua_marker[nama].set_text(nama)
    label_info.config(text="Klik titik jemput")


# tampilan
root = tkinter.Tk()
root.title("Navigasi Multi Lokasi")
root.geometry("1150x750")

# baris tombol
frame_atas = tkinter.Frame(root)
frame_atas.pack(side="top", fill="x")

tombol1 = tkinter.Button(frame_atas, text="Sesuai Urutan", command=tombol_urutan)
tombol1.pack(side="left")
tombol2 = tkinter.Button(frame_atas, text="Otomatis (Greedy)", command=tombol_greedy)
tombol2.pack(side="left")
tombol3 = tkinter.Button(frame_atas, text="Reset", command=tombol_reset)
tombol3.pack(side="left")

label_info = tkinter.Label(frame_atas, text="Klik titik jemput")
label_info.pack(side="left", padx=10)

# kotak hasil
kotak_hasil = tkinter.Text(root, width=45)
kotak_hasil.pack(side="right", fill="y")

# peta
peta = tkintermapview.TkinterMapView(root)
peta.pack(fill="both", expand=True)
peta.set_position(-7.2900, 112.7844)
peta.set_zoom(14)

# garis jalan
for jalan in daftar_jalan:
    peta.set_path([daftar_tempat[jalan[0]], daftar_tempat[jalan[1]]], color="gray", width=2)

# marker tiap tempat
for nama in daftar_tempat:
    lat = daftar_tempat[nama][0]
    lon = daftar_tempat[nama][1]
    marker = peta.set_marker(lat, lon, text=nama, command=klik_tempat, data=nama)
    semua_marker[nama] = marker

root.mainloop()
