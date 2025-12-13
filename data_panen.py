data_panen = {
    'lokasi1': {
        'nama_lokasi': 'Kebun A',
        'hasil_panen': {
            'padi': 1200,
            'jagung': 800,
            'kedelai': 500
        }
    },
    'lokasi2': {
        'nama_lokasi': 'Kebun B',
        'hasil_panen': {
            'padi': 1500,
            'jagung': 900,
            'kedelai': 450,
        }
    },
    'lokasi3': {
        'nama_lokasi': 'Kebun C',
        'hasil_panen': {
            'padi': 1100,
            'jagung': 750,
            'kedelai': 600
        }
    },
    'lokasi4': {
        'nama_lokasi': 'Kebun D',
        'hasil_panen': {
            'padi': 1300,
            'jagung': 850,
            'kedelai': 550
        }
    },
    'lokasi5': {
        'nama_lokasi': 'Kebun E',
        'hasil_panen': {
            'padi': 1400,
            'jagung': 950,
            'kedelai': 480
        }
    }
}

print("=== DATA PANEN ===")
for lokasi, data in data_panen.items():
    print(lokasi, data['nama_lokasi'])
    for tanaman, jumlah in data['hasil_panen'].items():
        print(tanaman, jumlah)
print()

print("=== JUMLAH HASIL JAGUNG DARI LOKASI 2 ===")
jagung_lokasi2 = data_panen['lokasi2']['hasil_panen']['jagung']
print(jagung_lokasi2)
print()

print("=== NAMA LOKASI DARI LOKASI 3 ===")
nama_lokasi3 = data_panen['lokasi3']['nama_lokasi']
print(nama_lokasi3)
print()

print("=== JUMLAH PADI DAN KEDELAI PERLOKASI")
padi_per_lokasi = {}
kedelai_per_lokasi = {}

for lokasi, data in data_panen.items():
    padi_per_lokasi[lokasi] = data['hasil_panen']['padi']
    kedelai_per_lokasi[lokasi] = data['hasil_panen']['kedelai']

print("Jumlah Padi: ", padi_per_lokasi)
print("Jumlah Kedelai: ", kedelai_per_lokasi)
print()

print("=== PERCABANGAN ===")
for lokasi, data in data_panen.items():
    padi = data['hasil_panen']['padi']
    jagung = data['hasil_panen']['jagung']

    if padi > 1300 or jagung > 800:
        print(data['nama_lokasi'], "memerlukan perhatian khusus")
    else:
        print(data['nama_lokasi'], "dalam kondisi baik")