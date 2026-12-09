# data_peta.py
# Data tempat dan jalan untuk graf

# nama tempat : (lintang, bujur)
daftar_tempat = {
    "Kampus C Unair": (-7.26630, 112.78600),
    "Galaxy Mall": (-7.27551, 112.78200),
    "PENS": (-7.27661, 112.79386),
    "Pakuwon City Mall": (-7.27656, 112.80357),
    "Kampus ITS": (-7.28167, 112.79472),
    "Asrama Haji": (-7.28389, 112.77861),
    "Univ. Narotama": (-7.28734, 112.77663),
    "Univ. Hang Tuah": (-7.29330, 112.79350),
    "Unitomo": (-7.29840, 112.76520),
    "Ubaya": (-7.31980, 112.76811),
}

# jalan dua arah (tempat A, tempat B)
daftar_jalan = [
    ("Kampus C Unair", "Galaxy Mall"),
    ("Kampus C Unair", "PENS"),
    ("Galaxy Mall", "Asrama Haji"),
    ("Galaxy Mall", "Kampus ITS"),
    ("PENS", "Kampus ITS"),
    ("PENS", "Pakuwon City Mall"),
    ("Pakuwon City Mall", "Univ. Hang Tuah"),
    ("Kampus ITS", "Univ. Hang Tuah"),
    ("Kampus ITS", "Univ. Narotama"),
    ("Asrama Haji", "Univ. Narotama"),
    ("Univ. Narotama", "Unitomo"),
    ("Unitomo", "Ubaya"),
    ("Univ. Hang Tuah", "Ubaya"),
]
