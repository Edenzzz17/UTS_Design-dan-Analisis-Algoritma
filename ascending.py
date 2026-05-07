def urut_merge(angka):

    if len(angka) <= 1:
        return angka

    tengah = len(angka) // 2

    bagian_kiri = angka[:tengah]
    bagian_kanan = angka[tengah:]

    print("Bagi :", bagian_kiri, "dan", bagian_kanan)

    bagian_kiri = urut_merge(bagian_kiri)
    bagian_kanan = urut_merge(bagian_kanan)

    hasil = []

    z = 0
    j = 0

    while z < len(bagian_kiri) and j < len(bagian_kanan):

        if bagian_kiri[z] < bagian_kanan[j]:
            hasil.append(bagian_kiri[z])
            z += 1
        else:
            hasil.append(bagian_kanan[j])
            j += 1

    while z < len(bagian_kiri):
        hasil.append(bagian_kiri[z])
        z += 1

    while j < len(bagian_kanan):
        hasil.append(bagian_kanan[j])
        j += 1

    print("Gabung :", hasil)

    return hasil


data_angka = [38, 27, 43, 3, 9, 82, 10]

print("Data sebelum diurutkan :", data_angka)

hasil = urut_merge(data_angka)

print("\nHasil akhir :", hasil)