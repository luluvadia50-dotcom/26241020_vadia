nama = input("masukkan nama:").strip()
nim = input("masukkan nim:").strip()

print("===== MANIPULASI STRING ===== ")
# 1. tampilkan nama dalam huruf kapital semua
print(f"nama kapital:{nama.upper()}")
# 2. tampilkan nama dengan title()
print(f"nama title :{nama.title()}")
# 3. hitung panjang nama 
print(f"panjang nama:{len(nama)}")
# 4. tampilkan huruf pertama dan terakhir nama 
print(f"huruf awal  : {nama [0]}")
print(f"huruf akhir : {nama [-1]}")
# 5. ambil dua karakter awal dan akhir nim 
print(f"awal nim  : {nim [:2]}")
print(f"akhir nim : {nim [-2:]}")

# 6. ulangi nim sebanyak dua kali 
print(f"NIM diulang : {nim*2}")

print("=================================")


