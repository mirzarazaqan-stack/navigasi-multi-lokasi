# graf.py
# Graf jalan + algoritma Dijkstra

import math


# jarak dua koordinat (km)
def hitung_jarak(koordinat1, koordinat2):
    # ubah ke radian
    lat1 = math.radians(koordinat1[0])
    lon1 = math.radians(koordinat1[1])
    lat2 = math.radians(koordinat2[0])
    lon2 = math.radians(koordinat2[1])

    # rumus haversine
    beda_lat = lat2 - lat1
    beda_lon = lon2 - lon1
    a = math.sin(beda_lat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(beda_lon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))
    jarak = 6371 * c

    return round(jarak, 2)


# buat graf (adjacency list)
def buat_graf(daftar_tempat, daftar_jalan):
    graf = {}

    # list kosong tiap tempat
    for nama in daftar_tempat:
        graf[nama] = []

    # isi tetangga dua arah
    for jalan in daftar_jalan:
        tempat_a = jalan[0]
        tempat_b = jalan[1]
        jarak = hitung_jarak(daftar_tempat[tempat_a], daftar_tempat[tempat_b])
        graf[tempat_a].append([tempat_b, jarak])
        graf[tempat_b].append([tempat_a, jarak])

    return graf


# Dijkstra dari satu titik awal
def dijkstra(graf, awal):
    jarak = {}
    sebelum = {}
    sudah = {}

    # awalnya semua tak hingga
    for titik in graf:
        jarak[titik] = 999999
        sebelum[titik] = None
        sudah[titik] = False
    jarak[awal] = 0

    for putaran in range(len(graf)):
        # cari jarak terkecil
        titik_sekarang = None
        for titik in graf:
            if sudah[titik] == False:
                if titik_sekarang == None or jarak[titik] < jarak[titik_sekarang]:
                    titik_sekarang = titik

        sudah[titik_sekarang] = True

        # perbarui jarak tetangga
        for tetangga in graf[titik_sekarang]:
            nama_tetangga = tetangga[0]
            bobot = tetangga[1]
            jarak_baru = jarak[titik_sekarang] + bobot
            if jarak_baru < jarak[nama_tetangga]:
                jarak[nama_tetangga] = round(jarak_baru, 2)
                sebelum[nama_tetangga] = titik_sekarang

    return jarak, sebelum


# susun jalur dari hasil Dijkstra
def ambil_jalur(sebelum, tujuan):
    jalur = []
    titik = tujuan

    # mundur sampai titik awal
    while titik != None:
        jalur.insert(0, titik)
        titik = sebelum[titik]

    return jalur
