import math

data = [3, 7, 12, 18, 21, 25, 30, 34, 40, 45]
cari = 25

jumlah = len(data)

langkah = int(math.sqrt(jumlah))

print("Jumlah langkah =", langkah)

awal = 0

print("\nProses Jump Search")

while data[min(langkah, jumlah) - 1] < cari:

    print("Cek index", min(langkah, jumlah) - 1, "=", data[min(langkah, jumlah) - 1])

    awal = langkah
    langkah += int(math.sqrt(jumlah))

    if awal >= jumlah:
        print("Data tidak ditemukan")
        break

print("\nBlok ditemukan dari index", awal, "sampai", min(langkah, jumlah) - 1)

print("\nProses pencarian linear")

while awal < min(langkah, jumlah):

    print("Cek index", awal, "=", data[awal])

    if data[awal] == cari:
        print("\nAngka", cari, "ditemukan pada index ke-", awal)
        break

    awal += 1