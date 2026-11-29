#type of variable

#string
nama = "hanif" 
nama_lengkap = "hanif ibrahim umbara"

#integer
umur = 16
kelas = 11

#float 
nilai_rata = 94.50

#boolean
isStudent = True #harus menggunakan kapital
isFemale = False
isMinor = True 

print("Biodata Murid")
print(f"nama: {nama}")
print(f"umur: {umur}")
print(f"kelas: {kelas}")
print(f"nilai rata rata: {nilai_rata}")

#Logika if-esle 

if isStudent:
    print("Dia adalah seorang pelajar")
else:
    print("Dia bukanlah seorang pelajar")
    
if isFemale:
    print("Dia adalah seorang perempuan")
else:
    print ("Dia adalah seorang laki laki")
    

#typecasting, the process to change one type of data to another
#For Example :
    
nama2 = "hanif ibrahim"
kelas2 = 11
nilai_rata2 = 94.2

nilai_rata2 = int(nilai_rata2)
print(nilai_rata2) #hasilnya akan berupah menjadi integer

kelas2 = float(kelas2) 
print(kelas2) #sebaliknya

nama2 = bool(nama2)
print(nama2) #akan menghasilkan true, kalo data kosong akan menghasilkan false
