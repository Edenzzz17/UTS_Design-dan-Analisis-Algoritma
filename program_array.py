nama_mahasiswa = ["Andi", "Budi", "Citra", "Dewi", "Eka", "Fajar", "Gita"]
nilai_mahasiswa = [78, 45, 90, 66, 55, 88, 92]

total = sum(nilai_mahasiswa)

rata = total / len(nilai_mahasiswa)

data_grade = {
    "A": [],
    "B": [],
    "C": [],
    "D": [],
    "E": []
}

for z in range(len(nilai_mahasiswa)):

    if nilai_mahasiswa[z] >= 85:
        data_grade["A"].append(nama_mahasiswa[z])

    elif nilai_mahasiswa[z] >= 70:
        data_grade["B"].append(nama_mahasiswa[z])

    elif nilai_mahasiswa[z] >= 60:
        data_grade["C"].append(nama_mahasiswa[z])

    elif nilai_mahasiswa[z] >= 50:
        data_grade["D"].append(nama_mahasiswa[z])

    else:
        data_grade["E"].append(nama_mahasiswa[z])

print("Total Nilai :", total)
print("Rata-rata Nilai :", rata)

print("\nData Grade Mahasiswa")

for grade, isi_nama in data_grade.items():

    print("\nGrade", grade)
    print("Jumlah Mahasiswa :", len(isi_nama))
    print("Nama :", ", ".join(isi_nama))