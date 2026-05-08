hp = int(input("Masukkan HP karakter saat ini : "))

if hp > 80:
    print("Kondisi Prima")
elif hp >= 30:
    print("Kondisi terluka, cari potion!")
elif hp > 0:
    print("Sekarat! Peringatan Merah!")
else:
    print("Game Over!")