#PROJECT GACHA BOX, 10 REWARDS
# Judul
#
#1. Lihat Hadiah ->
#2. Hadiahmu ->
#3. Mulai Gacha
#4. Keluar dari Game


#pilih opsi di atas (1-4) :
#os.system("cls")

#opsi 1
# Lihat Hadiah :
# 1.
# 2.
# 3. (sampai sepuluh)
#Tekan enter untuk kembali: 

#opsi 2
# Lihat kamu :
# 1.
# 2
# 3.

#opsi 3 Mulai gacha :
#tekan enter untuk memulai
#
# kamu mendapatkan ******* !
#Apakah kmu ingin lanjut main (y/n) :

# opsi 4 keluar dari game:
# os.system("cls")
#break


# acak = random.randint(1,10)
# if acak > 0 and acak < 6 : #i sd 5
#     print("silver")
# elif acak > 5 and acak < 11 :
#     print("Gold")

import random,os

semua_hadiah = ""
while True: 
    os.system("cls")
    print("🐟🐠"*3,"SEA TREASURE GACHA BOX","🐟🐠"*3)
    print()
    print("Opsi Pilihan :\n1. Lihat Hadiah\n2. Lihat Hadiahmu\n3. Mulai Gacha\n4. Keluar")
    print()
    opsi_pilihan = int(input("Pilih (1/2/3/4) : "))



    if opsi_pilihan == 1:
        os.system("cls")
        print()
        print("---== HADIAH ==--")
        print("── .✦🎣"*4)
        print()
        print("💠EXTREMELY RARE💠\nBlack Tahitian Pearls" )
        print()
        print("💎RARE💎\nMelo Melo Pearls\nConch Pearls")
        print()
        print("🍥COMMON🍥\nIkan Tuna\nIkan Bawal\nLobster\nSepatu\nSendal Karet\nSampah Plastik")
        print()
        print("── .✦🎣"*4)
        print()
        input("Tekan ENTER untuk kembali ke halaman utama....")


    elif opsi_pilihan == 3:
        os.system("cls")
        print()
        acak = random.randint(1,50)
        if acak == 1:
            hadiah = "Black tahitian Pearls"
        elif acak > 1 and acak < 4:
            hadiah = random.choice(["Melo Melo Pearls","Conch Pearls"])
        else :
            hadiah = random.choice(["Ikan Tuna","Ikan Bawal","Lobster","Sepatu","Sendal Karet","Sampah Plastik"])
        semua_hadiah += "-" + hadiah + "\n" # Untuk update opsi 2
        print("Kamu mendapatkan:",hadiah)
        print()
        input("Tekan ENTER untuk kembali ke halaman utama....") # tugas input supaya tidak menghapus tampilan secara langsung
            


    elif opsi_pilihan == 2:
        os.system("cls")
        print("Berikut hadiah yang kamu dapatkan : ")
        if semua_hadiah == "":
            print()
            print("❌Anda belum Mendapatkan Hadiah Apapun❌")
        else: print(semua_hadiah)
        print()
        input("Tekan ENTER untuk kembali ke halaman utama....")

    elif opsi_pilihan == 4:
        os.system("cls")
        break
    else: print("Mohon untuk mengisi pilihan yang telah disediakan!")

# user = input("Apakah anda ingin mengulang permainan ini? (y/n) : ").lower()
# if user == "n":
#     break





    



