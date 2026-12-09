# algoritma.py
# Mode "Sesuai Urutan" dan "Greedy"

from graf import dijkstra, ambil_jalur


# satu ruas perjalanan
def buat_ruas(dari, ke, jalur, jarak):
    ruas = {}
    ruas["dari"] = dari
    ruas["ke"] = ke
    ruas["jalur"] = jalur
    ruas["jarak"] = jarak
    return ruas


# jumlah jarak semua ruas
def hitung_total(daftar_ruas):
    total = 0
    for ruas in daftar_ruas:
        total = total + ruas["jarak"]
    return round(total, 2)


# mode 1: ikut urutan klik
def rute_sesuai_urutan(graf, titik_jemput, daftar_antar):
    daftar_ruas = []
    posisi = titik_jemput

    for tujuan in daftar_antar:
        # jalan terpendek ke tujuan
        jarak, sebelum = dijkstra(graf, posisi)
        jalur = ambil_jalur(sebelum, tujuan)
        daftar_ruas.append(buat_ruas(posisi, tujuan, jalur, jarak[tujuan]))

        # pindah posisi kurir
        posisi = tujuan

    return daftar_ruas


# mode 2: greedy (terdekat dulu)
def rute_greedy(graf, titik_jemput, daftar_antar):
    daftar_ruas = []
    posisi = titik_jemput

    # salin list tujuan
    sisa_tujuan = []
    for tujuan in daftar_antar:
        sisa_tujuan.append(tujuan)

    while len(sisa_tujuan) > 0:
        jarak, sebelum = dijkstra(graf, posisi)

        # pilih tujuan terdekat
        tujuan_terdekat = sisa_tujuan[0]
        for tujuan in sisa_tujuan:
            if jarak[tujuan] < jarak[tujuan_terdekat]:
                tujuan_terdekat = tujuan

        jalur = ambil_jalur(sebelum, tujuan_terdekat)
        daftar_ruas.append(buat_ruas(posisi, tujuan_terdekat, jalur, jarak[tujuan_terdekat]))

        # hapus dari sisa, pindah posisi
        sisa_tujuan.remove(tujuan_terdekat)
        posisi = tujuan_terdekat

    return daftar_ruas
