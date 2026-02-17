#Membuat list teman berisikan 5 nama
teman = ["Fajar", "Alif", "Raka", "Riza", "Fajar"]
print(teman)

#Tamplikan salah satu nya
print(teman[0])

#Tambah teman
teman.append("Holvi")

#Remove teman
teman.remove("Raka")

#Ganti nama teman
teman[1]= "Sandy"
print(teman)

angka= [10,20,30,40,50]
jumlah= len(angka)
print(len(angka))
max(angka)
print(max(angka))
min(angka)
print(min(angka))

rata= sum(angka)
hasil=rata / jumlah
print(hasil)

print("Menampilkan isi seluruh list :", teman)
print(teman[0])
print(teman[4])
print("Menambahkan teman :", teman[4])
print("Mengganti element ke dua :", teman[1])