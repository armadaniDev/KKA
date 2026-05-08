print("--- Sistem penghitungan skor ---")
koin = int(input("Masukkan jumlah koin yang didapat : "))
musuh = int(input("Masukkan jumlah musuh yang dikalahkan : "))

total_point = (koin * 10) + (musuh * 50)
print("Total Poin : ", total_point)