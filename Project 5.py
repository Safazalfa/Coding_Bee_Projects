#PROJECT BATU GUNTING KERTAS
#Judul
#
#Opsi / pilihan
#1. gunting
#2. batu
#3. kertas
#
#Player 1 = Batu
#Player 2 = kertas

#if player 1 = batu and == kertas :
    #print ("pemenangnya p2")

#kemungkinan conditional ga sampe 10
import os
os.system("cls")
print()
print()
while True:
    print()
    print()
    print("❀⋆.ೃ࿔*:･°❀⋆.ೃ࿔*:･","Batu Gunting Kertas","❀⋆.ೃ࿔*:･°❀⋆.ೃ࿔")
    print()
    print("Opsi pilihan :")
    print("♡ Gunting")
    print("♡ Batu")
    print("♡ Kertas")
    print()

    print()
    pilih1 = str(input("Pemain 1 : ")).lower()
    print()
    pilih2 = str(input("Pemain 2 : ")).lower()
    print()
    if pilih1 == "gunting" and pilih2 == "gunting":
        print("="*13,"✂️Pemain 1 Memilih Gunting✂️","="*13)
        print(" "*20,"VS")
        print("="*10,"✂️Pemain 2 Memilih Gunting✂️","="*10)
        print()
        print()
        print(" "*18,"🔥SERI🔥")

    elif pilih1 == "gunting" and pilih2 == "batu":
        print("="*10,"✂️Pemain 1 Memilih Gunting✂️","="*10)
        print(" "*20,"VS")
        print("="*10,"🪨Pemain 2 Memilih Batu🪨","="*10)
        print()
        print()
        print(" "*13,"🏆Pemain 2 Menang!🏆")

    elif pilih1 == "gunting" and pilih2 == "kertas":
        print(" "*10,"✂️Pemain 1 Memilih Gunting✂️"," "*10)
        print("="*20,"VS","="*20)
        print(" "*10,"📄Pemain 2 Memilih Kertas📄"," "*10)
        print()
        print()
        print(" "*13,"🏆Pemain 1 Menang!🏆")


    elif pilih1 == "batu" and pilih2 == "kertas":
        print(" "*10,"🪨Pemain 1 Memilih Batu🪨"," "*10)
        print("="*20,"VS","="*20)
        print(" "*10,"📄Pemain 2 Memilih Kertas📄"," "*10)
        print()
        print()
        print(" "*13,"🏆Pemain 2 Menang!🏆")

    elif pilih1 == "batu" and pilih2 == "batu":
        print(" "*10,"🪨Pemain 1 Memilih Batu🪨"," "*10)
        print("="*20,"VS","="*20)
        print(" "*10,"🪨Pemain 2 Memilih Batu🪨"," "*10)
        print()
        print()
        print(" "*18,"🔥SERI🔥")

    elif pilih1 == "batu" and pilih2 == "gunting".lower():
        print(" "*10,"🪨Pemain 1 Memilih Batu🪨"," "*10)
        print("="*20,"VS"," "*20)
        print(" "*10,"✂️Pemain 2 Memilih Gunting✂️"," "*10)
        print()
        print()
        print(" "*13,"🏆Pemain 1 Menang!🏆")


    elif pilih1 == "kertas" and pilih2 == "kertas".lower():
        print(" "*10,"📄Pemain 1 Memilih Kertas📄"," "*10)
        print("="*20,"VS","="*20)
        print(" "*10,"📄Pemain 2 Memilih Kertas📄"," "*10)
        print()
        print()
        print(" "*18,"🔥SERI🔥")

    elif pilih1 == "kertas" and pilih2 == "batu".lower():
        print("="*10,"📄Pemain 1 Memilih Kertas📄","="*10)
        print(" "*20,"VS")
        print("="*10,"🪨Pemain 2 Memilih Batu🪨","="*10)
        print()
        print()
        print(" "*13,"🏆Pemain 1 Menang!🏆")

    elif pilih1 == "kertas" and pilih2 == "gunting".lower():
        print(" "*10,"📄Pemain 1 Memilih Kertas📄"," "*10)
        print("="*20,"VS","="*20)
        print(" "*10,"✂️Pemain 2 Memilih Gunting✂️"," "*10)
        print()
        print()
        print(" "*13,"🏆Pemain 2 Menang!🏆")
    else : print("Isi opsi yang tersedia")
    print()
    print()


    user = str(input("Apakah anda ingin mengulang permainan? (iya/tidak): ")).lower()
    if user == "iya":
        continue
    if user == "tidak":
        break  




