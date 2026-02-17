#fungtion
def plus(a,b):
    return a + b
def minus(a,b):
    return a - b
hasil= minus(10,10)
print(hasil)
hasil= plus(10,10)
print(hasil)

def sapa(nama):
    print(nama,"selamat belajar")
    sapa("gafan")
    sapa("fauzi")
    sapa("baron")

def umur(nilai):
    if nilai > 20:
        return "dewasa"
    elif nilai > 17:
        return "remaja"
    else:
        return "anak kecil"
while True:
    user=int(input("masukan umur (1 untuk berhenti):"))
    if user ==1:
        print("already done")
        break
    print(umur(user))