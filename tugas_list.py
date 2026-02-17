#Nomor 1
teman =["Gafan", "Fajar", "Holvi", "Riza", "Raka"]
print("Isi list teman:", teman)
print("Element pertama:", teman[0])
print("Element terakhir:", teman[4])

#Nomor 2
teman.append("Alif")
print("Isi list telah ditambahkan:", teman)

#Nomor 3
teman.pop(4)
print("List telah di hapus:", teman)

#Nomor 4
teman[2] ="Yazid"
print("List telah di ganti:", teman)

#Nomor 5
print("="*32)
angka=(10,20,30,40,50)
jumlah_element=len(angka)
nilai_maksimum=max(angka)
nilai_minimum=min(angka)
rata_rata=sum(angka) / jumlah_element

#menampilkan hasil
print("List angka:", angka)
print("Jumlah element:", jumlah_element)
print("Nilai maksimum:", nilai_maksimum)
print("Nilai minimum:", nilai_minimum)
print("Rata-rata:", rata_rata)