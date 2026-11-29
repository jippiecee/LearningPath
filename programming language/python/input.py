# INPUT
# input() = ngambil data yang diketik user lewat keyboard
# PENTING: apa pun yang diketik, hasilnya SELALU string

# string (aman, nggak perlu convert)
nama = input("Masukkan nama: ")
nama_lengkap = input("Masukkan nama lengkap: ")

# integer (harus di-convert pakai int)
umur = int(input("Masukkan umur: "))
kelas = int(input("Masukkan kelas: "))

# float (harus di-convert pakai float)
nilai_rata = float(input("Masukkan nilai rata-rata: "))

# boolean (input() nggak bisa langsung jadi bool, jadi dibandingin dulu)
isStudent = input("Apakah pelajar? (y/n): ").lower() == "y"
isFemale = input("Apakah perempuan? (y/n): ").lower() == "y"
isMinor = umur < 18  # nggak perlu input, dihitung dari umur

print("\nBiodata Murid")
print(f"nama: {nama}")
print(f"nama lengkap: {nama_lengkap}")
print(f"umur: {umur}")
print(f"kelas: {kelas}")
print(f"nilai rata rata: {nilai_rata}")

# Logika if-else
if isStudent:
    print("Dia adalah seorang pelajar")
else:
    print("Dia bukanlah seorang pelajar")

if isFemale:
    print("Dia adalah seorang perempuan")
else:
    print("Dia adalah seorang laki laki")

if isMinor:
    print("Dia masih di bawah umur")
else:
    print("Dia sudah dewasa")


# EKSPERIMEN: kenapa harus di-convert?
umur_str = input("Ketik umur lagi: ")
print(type(umur_str))        # <class 'str'>, bukan int!
print(umur_str + umur_str)   # kalau ketik 17 hasilnya "1717", bukan 34
print(int(umur_str) + 1)     # baru ini yang bener