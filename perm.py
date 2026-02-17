while True:
    print("\n=== Program Penilaian ===")
    print("Ketik 'stop' kapan saja untuk keluar.\n")

    # Input nilai ujian
    nilai_input = input("Masukkan nilai ujian: ")
    if nilai_input.lower() == "stop":
        print("Program dihentikan.")
        break

    if not nilai_input.isdigit():
        print("Input nilai harus berupa angka!")
        continue

    nilai = int(nilai_input)

    if nilai >= 90:
        print("Nilai Anda: A")
    elif nilai >= 80:
        print("Nilai Anda: B")
    elif nilai >= 70:
        print("Nilai Anda: C")
    else:
        print("Nilai Anda: D")

    print("\nData berhasil diproses ✅")