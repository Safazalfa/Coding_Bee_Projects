"""
1. beli tiket
2. beli snack
3. refund


"""
import os, time

def header():
    print()
    print("----=🎫 CINEMA 07 🎫=----")
    print()

data = [[1,2,3,4,5],["A","B","C","D","E"],["🟢","🟢","🟢","🟢","🟢"],["🟢","🟢","🟢","🟢","🟢"],["🟢","🟢","🟢","🟢","🟢"],["🟢","🟢","🟢","🟢","🟢"],["🟢","🟢","🟢","🟢","🟢"]]

makanan = []

saldo = (0)

tiket_dibeli = []



        
def list_makanan():
    os.system("cls")
    header()
    print(f"Cemilan yang Tersedia:\n1. French Toast🥐 (Rp. 15000)\n2. Nachos🥗 (Rp.20000)\n3. Coca Cola🍹 (Rp.8000)\n4. Milo🥛 (Rp. 6000)")
    print()
    print(f"Snack yang kamu miliki :")
    for a in makanan:
        print(a)
    print()
    


def kursi_update():
    os.system("cls")
    header()
    print("="*19)
    print("🔵"*3,"LAYAR","🔵"*3)
    print("="*19)
    print()
    print(f"🟢 = Kursi Tersedia\n🔴 = Kursi Terisi")
    print()
    for a in data[0]:
        print(" ",a,end=" ")  
    
    n = 0
    for a in data[1]:
        # print(f"\n{a} {data[2+n]}")
        print("\n",a,end=" ")
        for b in data[n+2]:
            print(b,end=" ") 
        n += 1

def salah():
    print("❌MOHON UNTUK MENGISI KOLOM SESUAI PERINTAH❌")
    input("Tekan ENTER untuk mengulang!")
    os.system("cls")
    

def proses_makanan():
    os.system("cls")
    print()
    print()
    print("🍴👩🏽‍🍳Pesananmu sedang diproses👩🏽‍🍳🍴")
    time.sleep(2)
    list_makanan()
    print(f"💵Total Saldo💵 : Rp. {saldo}")
    input("Tekan ENTER untuk kembali")


while True:
    while True:
        try:
            os.system("cls")
            header()
            print(f"Total Saldo: Rp. {saldo}")
            saldo1 = int(input(f"Isi Saldo (MINIMAL Rp. 50000) : "))
            break
        except: salah()
    saldo += saldo1
    if saldo < 50000:
        print("MOHON UNTUK MENGISI SESUAI PERINTAH")
        input()
        saldo = 0
    else:
        break   
    
    
    



while True:
    while True:
        try:
                os.system("cls")
                header()
                print(f"💵Total Saldo💵: Rp. {saldo}")
                print(f"\n1. Beli Tiket\n2. Pengembalian Tiket\n3. Beli Snack")
                print()
                pilih = int(input("Pilih Opsi (1-3) : "))
                break
        except: salah()
            
    
    if pilih == 1 and saldo >=20000:
        os.system("cls")
        kursi_update()
        # saldo -= 20000
        
        while True:
            try:       
                print()
                print()
                kursi_update()
                print()
                print()
                print(f"Harga 1 Tiket: Rp. 20000\nTotal Saldo: {saldo}")
                kursi = int(input(f"\n🎟️BELI TIKET🎟️\nPilih Nomor Bangku (1-5) : "))
                
            

                if kursi < 1 or kursi > 5:
                    print("✖️Isi kolom dengan angka yang valid✖️")
                    input("\nTekan ENTER untuk kembali!")
                    break

                huruf = input("Pilih Huruf (A-C) : ").upper()
                if huruf not in ["A","B","C","D","E"]:
                    print("✖️Isi kolom dengan huruf yang valid✖️")
                    input("\nTekan ENTER untuk kembali")
                    break
            
            
                data2 = {"A":2,"B":3,"C":4,"D":5,"E":6}

                if data[data2[huruf]][kursi-1]=="🔴":
                    print("Kursi Telah Terisi!")
                    input("Tekan ENTER untuk kembali")
                    break
                

                if huruf == "A":
                    data[2][kursi-1] = "🔴"
                    saldo -= 20000
                # variable_array[index2D][index1D] = new_data
                elif huruf == "B":
                    data[3][kursi-1] = "🔴"
                    saldo -= 20000
                elif huruf == "C":
                    data[4][kursi-1] = "🔴"
                    saldo -= 20000
                elif huruf == "D": 
                    data[5][kursi-1] = "🔴"
                    saldo -= 20000
                elif huruf == "E":
                    data[6][kursi-1] = "🔴"
                    saldo -= 20000
                else: print("Mohon untuk mengisi sesuai perintah")
        
                
                tiket_dibeli.append(f"{kursi}{huruf}")
                kursi_update()
                print()
                input("\nTiket berhasil diBeli✅\nTekan ENTER untuk kembali")
                break
            except: salah()


    elif pilih == 1 and saldo < 20000:
        print()
        print("✖️SALDO TIDAK MENCUKUPI✖️")
        print()
        input("Tekan ENTER untuk kembali!")
    elif pilih == 2:
        os.system("cls")
        header()
        kursi_update()
        print()
        print()
        print()
        print(f"Kursi yang Telah dibeli:")
        for a in tiket_dibeli:
            print(a,",",end="")
            
        print()
        try:
            tiket_refund = input("Tiket yang ingin diKembalikan (contoh : 1A/2B): ").upper()
            if tiket_refund not in tiket_dibeli:
                os.system("cls")
                kursi_update()
                print()
                print("✖️Tiket tidak ditemukan✖️")
                input("Tekan ENTER untuk kembali")
                continue
        except:print("Mohon mengisi sesuai petunjuk")

        # Parsing
        angka = int(tiket_refund[0])
        huruf = tiket_refund[1]

        data2 = {"A":2,"B":3,"C":4,"D":5,"E":6}

        # Kursi kembali tersedia
        data[data2[huruf]][angka-1] = "🟢"
        # variable_array[index2D][index1D] = new_data

        #Hapus kursi dari tiket_dibeli
        tiket_dibeli.remove(tiket_refund)

        # Tambah saldo
        saldo += 20000

        kursi_update()
        input("\nTiket Berhasil diKembalikan✅\nTekan ENTER untuk kembali!")


        
    elif pilih == 3:
        os.system("cls")
        header()
        print(f"Cemilan yang Tersedia:\n1. French Toast🥐\n2. Nachos🥗\n3. Coca Cola🍹\n4. Milo🥛")
        print()
        print(f"Snack yang kamu miliki :")
        for a in makanan:
            print(a)
        print()
        
        while True:
            try:
                list_makanan()
                print(f"💵Total Saldo💵 : Rp. {saldo}")
                print()
                
                pilih1 = int(input("Pilih (1-4) : "))
                if pilih1 == 1 and saldo >= 15000 :
                    # variable_array.append("New Data")
                    makanan.append("French Toast🥐")
                    saldo -= 15000
                    proses_makanan()
                elif pilih1 ==2 and saldo >= 20000:
                    makanan.append("Nachos🥗")
                    saldo -= 20000
                    proses_makanan()
                elif pilih1 ==3 and saldo >= 8000:
                    makanan.append("Coca Cola🍹")
                    saldo -= 8000
                    proses_makanan()
                elif pilih1 ==4 and saldo >= 6000:
                    makanan.append("Milo🥛")
                    saldo -= 6000
                    proses_makanan()
                else: print("\nSALDO TIDAK MENCUKUPI")
                break
            except: salah()
    else: salah()
    input()
   