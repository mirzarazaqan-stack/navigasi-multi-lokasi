# buat_animasi.py
# Membuat gambar & GIF simulasi untuk README
# Jalankan: python buat_animasi.py

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

from data_peta import daftar_tempat, daftar_jalan
from graf import buat_graf, hitung_jarak
from algoritma import rute_sesuai_urutan, rute_greedy, hitung_total

UNGU = "#6366f1"
ORANYE = "#f97316"

# contoh pesanan
titik_jemput = "Kampus ITS"
daftar_antar = ["Ubaya", "Kampus C Unair", "Univ. Hang Tuah", "Galaxy Mall"]

# hitung kedua rute
graf = buat_graf(daftar_tempat, daftar_jalan)
ruas_urutan = rute_sesuai_urutan(graf, titik_jemput, daftar_antar)
ruas_greedy = rute_greedy(graf, titik_jemput, daftar_antar)

# folder gambar
if not os.path.exists("gambar"):
    os.makedirs("gambar")


# gambar jalan dan titik
def gambar_dasar(ax, tampil_jarak, warnai_pesanan):
    # garis jalan
    for jalan in daftar_jalan:
        a = daftar_tempat[jalan[0]]
        b = daftar_tempat[jalan[1]]
        ax.plot([a[1], b[1]], [a[0], b[0]], color="#cbd5e1", linewidth=2, zorder=1)

        # angka jarak
        if tampil_jarak:
            jarak = hitung_jarak(a, b)
            ax.text((a[1] + b[1]) / 2, (a[0] + b[0]) / 2, f"{jarak:.2f}", fontsize=8,
                    ha="center", va="center", color="#374151",
                    bbox=dict(facecolor="white", edgecolor="#9ca3af", pad=1.5))

    # titik tempat
    for nama in daftar_tempat:
        lat = daftar_tempat[nama][0]
        lon = daftar_tempat[nama][1]
        warna = "white"
        if warnai_pesanan and nama == titik_jemput:
            warna = "#6ee7b7"
        elif warnai_pesanan and nama in daftar_antar:
            warna = "#fecaca"
        ax.scatter(lon, lat, s=170, color=warna, edgecolor="#111827", linewidth=1.5, zorder=3)
        ax.text(lon, lat + 0.0021, nama, ha="center", fontsize=8, zorder=4)

    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_aspect("equal")
    ax.set_xlim(112.758, 112.811)
    ax.set_ylim(-7.3235, -7.2615)


# satu panel rute
def gambar_panel(ax, judul, daftar_ruas, warna, jumlah_ruas):
    ax.clear()
    gambar_dasar(ax, False, True)

    teks = ""
    total = 0
    for i in range(jumlah_ruas):
        ruas = daftar_ruas[i]

        # garis ruas
        list_lat = []
        list_lon = []
        for nama in ruas["jalur"]:
            list_lat.append(daftar_tempat[nama][0])
            list_lon.append(daftar_tempat[nama][1])
        ax.plot(list_lon, list_lat, color=warna, linewidth=4, alpha=0.85, zorder=2)

        # nomor kunjungan
        tujuan = daftar_tempat[ruas["ke"]]
        ax.text(tujuan[1], tujuan[0], str(i + 1), ha="center", va="center",
                fontsize=8, fontweight="bold", zorder=5)

        total = total + ruas["jarak"]
        teks = teks + f"{i + 1}. {ruas['dari']} -> {ruas['ke']}: {ruas['jarak']:.2f} km\n"

    teks = teks + f"Total: {total:.2f} km"
    ax.set_title(judul, fontsize=13, fontweight="bold", color=warna)
    ax.text(0.98, 0.02, teks, transform=ax.transAxes, fontsize=8.5, ha="right", va="bottom",
            bbox=dict(facecolor="white", edgecolor=warna, pad=5))


# gambar graf
fig, ax = plt.subplots(figsize=(7, 7.5))
gambar_dasar(ax, True, False)
ax.set_title("Graf jalan (bobot = jarak km)", fontsize=13, fontweight="bold")
fig.tight_layout()
fig.savefig("gambar/graf.png", dpi=110)
plt.close(fig)
print("tersimpan: gambar/graf.png")


# gif simulasi
fig, kedua_ax = plt.subplots(1, 2, figsize=(12, 6.8))
ax_kiri = kedua_ax[0]
ax_kanan = kedua_ax[1]
judul_atas = ("Jemput: " + titik_jemput + "   |   Antar (urutan klik): "
              + ", ".join(daftar_antar))
fig.suptitle(judul_atas, fontsize=11)

jumlah_ruas = len(daftar_antar)


# isi tiap frame
def gambar_frame(nomor):
    # frame terakhir ditahan
    if nomor > jumlah_ruas:
        nomor = jumlah_ruas
    gambar_panel(ax_kiri, "Sesuai Urutan", ruas_urutan, UNGU, nomor)
    gambar_panel(ax_kanan, "Otomatis (Greedy)", ruas_greedy, ORANYE, nomor)


animasi = FuncAnimation(fig, gambar_frame, frames=jumlah_ruas + 3)
animasi.save("gambar/simulasi.gif", writer=PillowWriter(fps=0.8), dpi=80)
plt.close(fig)
print("tersimpan: gambar/simulasi.gif")

print("Total Sesuai Urutan:", hitung_total(ruas_urutan), "km")
print("Total Greedy       :", hitung_total(ruas_greedy), "km")
