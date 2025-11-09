
# PROJECT PERPUSTAKAAN
# var_keranjang = str
# JUDUL
# 
# BERAPA BANYAK BUKU YANG INGIN DIPINJAM : 5 (menggunakan repeat program)
# 
# 5 buku yang bisa dipinjam
# Masukkan nama buku :
# Masukkan nama buku :
# Masukkan nama buku :
# Masukkan nama buku :
# Masukkan nama buku :

# Semua buku yang diinput akan di simpan kedalam    1 variabel (increment)
# str + nama satu2 buku
# pakai os.system("cls")


# #Increment menggunakan STRING
# tulisan = "mobil"
# print(tulisan)

# tulisan = tulisan + "balap"
# print(tulisan)

# #INCREMENT menggunakan INTEGER
# angka = 1
# print(angka)

# angka = angka + 1
# print(angka)
semua_nama = ""

while True: 
    import os
    os.system("cls")

    print("="*15,"PERPUSTAKAAN","="*15)
    print()
    print()
    num = 0
    var_keranjang = int(input("Berapa banyak buku yang ingin dipinjam? : "))
    while var_keranjang > num:
        namaBUKU = str(input("Masukkan nama buku : ")).lower()
        num = num + 1
        semua_nama = semua_nama + namaBUKU + ", "
    print()
    print()
    print("Berikut semua buku yang anda pinjam:","\n",semua_nama)
    print()

    user = str(input("Apakah anda ingin mengulang program ini? (iya/tidak) : ")).lower()
    if user == "tidak":
        break
    if user == "iya":
        continue
    
# ==CARA CEPET==
# while var_keranjang > num:
#         namaBUKU = str(input("Masukkan nama buku : ")).lower()
#         num += 1
#         semua_nama += namaBUKU + ", "

    
#2. Manipulasi tipe data dengan variabel/mengubah looping program menjadi repeat program
# num = 1
# user = int(input("mau berapa kali ditampilkan? : "))

# while num < user :
#     print("BUKU")
#     num = num + 1
#     num += 1 #cara cepat 
# import os
# os.system("cls")


print("Halo\nDunia")

###
buku = ""
num = 1
while num < 4 :
    user = input("Masukkan ke - " + str(num) + ": ")
    buku = buku + str(num) + " " + user + "\n"
    # buku = buku + user
    num += 1 

    


