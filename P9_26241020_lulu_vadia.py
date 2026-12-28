nama=input("masukkan nama lengkap:")
nim=input("masukkan nim:")
nilai=float(input("masukkan nilai akhir:"))
kehadiran=float (input("masukkan kehadiran(%):"))
# tugas 1:if-elif-else ->simpan nilai huruf a/b/c/d
if nilai >=85:
    nilai_huruf="A"
elif nilai >=75:
    nilai_huruf="B"
elif nilai >=65:
    nilai_huruf="C"
else:
    nilai_huruf ="D"
#tugas 2:satu if-else-dengan operator and 
#kedua syarat:nilai >=70 dan kehadiran >=80
if nilai >=70 and kehadiran >=80:
    status="lulus"
else:
    status="tidak lulus"

#tugas 3:tampilkan laporan hasil dengan print()
print("==========HASIL AKADEMIK==========")
print("nama       :",nama)
print("nim        :",nim)
print("nilai akhir:",nilai)
print("kehadiran  :",str(kehadiran)+"%")
print("nilai huruf:",nilai_huruf)
print("status     :",status)
print("============================")

