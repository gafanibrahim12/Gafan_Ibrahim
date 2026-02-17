while True:
  print("Data Nilai Mahasiswa")
  name_of_user=input("Masukan Nama Mahasiswa:")
  grade_of_user=float(input("Masukan Nilai Mahasiswa:"))

  if grade_of_user >=95:
        status_grade ="A"
  elif grade_of_user >=85:
        status_grade ="B"
  elif grade_of_user >=75:
        status_grade ="C"
  else :
        status_grade="D"
  print("===Hasil Nilai Mahasiswa===")
  print("Nama Mahasiswa : ", name_of_user)
  print("Nilai Mahasiswa : ", grade_of_user)
  print("Predikat Nilai : ", status_grade)
    
  choose=input("Apakah ingin melanjutkan lagi ya/tidak :")
  if choose.lower() == "tidak":
    print("Program Selesai!")
    break