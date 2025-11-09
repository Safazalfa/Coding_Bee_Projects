import random,os

while True:
    os.system("cls")
    print("="*14,"BATU KERTAS GUNTING","="*14)
    print()
    print("Opsi pilihan: \nBatu\nGunting\nKertas")
    print()
    print()
    player1 = input(("Pilih : ")).lower()

    player2 = "batu","gunting","kertas"
    pilih = random.choice(player2)
 

    print(player1,"(kamu) VS",pilih)

    if player1 == "batu" and pilih == "batu":
        print()
        print("! SERI !")
    elif player1 == "batu" and pilih == "kertas":
        print()
        print("KAMU KALAH")
    elif player1 == "batu" and pilih == "gunting":
        print()
        print("KAMU MENANG!")

    elif player1 == "kertas" and pilih == "batu":
        print()
        print("Kamu menang!")
    elif player1 =="kertas" and pilih == "kertas":
        print()
        print("! SERI !")
    elif player1 == "kertas" and pilih == "gunting":
        print()
        print("Kamu KALAH!")

    elif player1 == "gunting" and pilih == "batu":
        print()
        print("kamu KALAH!")
    elif player1 == "gunting" and pilih == "kertas":
        print()
        print("Kamu menang")
    elif player1 == "gunting" and pilih == "gunting" :
        print()
        print("! SERI !")

    else: print("Isi opsi yang tersedia !")

    user = input("Apakah anda ingin mengulang permainan ini? (Y/N) : ").upper()

    if user == "Y":
        continue
    elif user == "N":
        break
    else: print("Isi dengan opsi yang tersedia")




