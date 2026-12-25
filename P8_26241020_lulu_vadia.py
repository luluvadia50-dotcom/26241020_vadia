nama=input("masukkan nama:")
nim=input("masukkam nim:")
dua_digit=nim[-2:]
angka=int(dua_digit)
#TODO 1:if-else terpisah untuk genap/ganjil
if angka % 2 == 0:
    jenis_bilangan = "genap"
else:
    jenis_bilangan = "ganjil"
#TODO 2:if-else terpisah untuk kategori angka>=50
if angka >=50:
    kategori_angka="50 atau lebih"
else:
    kategori_angka="kurang dari 50"
print()
print("==========ANALISIS NIM==========")
print(f"nama           :{nama.title()}")
print(f"nim            :{nim}")
print(f"dua digit akhir:{dua_digit}")
print(f"jenis bilangan :{jenis_bilangan}")
print(f"kategori angka :{kategori_angka}")
print("=================================")
