"""
1. log in
2. register

coba enskripsi
teknik enskripsi subtitusi, blocking, permutasi,ekspansi,pemampatan

"""
import os,time,random

def header():
    print("="*29)
    print(f">>📚PERPUSTAKAAN DIGITAL📚<<")
    print("="*29)
    print()

def salah():
    print()
    input("✖️Mohon Untuk Mengisi Sesuai Perintah✖️")

def halaman():
    input("💠Tekan ENTER untuk kembali ke halaman utama💠")

def data_username(username):
    return os.path.exists(f"{username}.txt") # -> Kalau file ada, berarti True, jika tidak ada, false

    # return -> mengirimkan True/False ini ke tempat fungsi dipanggil
    # os.path.exists(f"{username}.txt") -> fungsi yang mengecek apakah sebuah file atau folder ada di komputer.


nama_buku = ["The Cruel Prince","The Wicked King","The Queen of Nothing","Tuesdays with Morrie","La La Land","The Let Them Theory","The Mountain Is You","Men Are From Mars, Women Are From Venus","A Gentle Reminder","The Little Prince"]
data_perpus = []
data_passw = []

while True:

    while True:
        try:
            os.system("cls")
            header()
            print("1. Buat Akun\n2. Log in\n3. Lupa Password")
            print()
            user = int(input("-> Pilih ( 1 / 2 / 3 ): "))

            if user == 1 or user ==2 or user == 3:
                break
            else: salah()
        except: salah()

    if user == 1: # Buat Akun
        os.system("cls")
    
        while True: # Username (Buat Akun)
            try:
                print("==📑 BUAT AKUN BARU 📑==")
                print()
                username = str(input("Nama Akun Baru: ")).upper()
                if not data_username(username):
            #       -> not di sini membalik logika True/False dari fungsi
            #   Kalau file ada -> True, jadi if not True
            #   File harus dalam keadaan false (berarti file/akun belum ada)
                    break
                else: 
                    print()
                    input("✖️NAMA TIDAK TERSEDIA! GUNAKAN NAMA LAIN✖️")
                    os.system("cls")

            except: 
                print()
                input("✖️NAMA TIDAK TERSEDIA! GUNAKAN NAMA LAIN✖️")
                os.system("cls")
                
            
        while True: # Password (Buat Akun)
            try:
                passw = str(input("Buat Kata Sandi : "))
                passw1 = str(input("Konfirmasi Kata Sandi :"))

                if passw == passw1 : 
                    data_passw.append(passw)
                    break
                else: 
                    print()
                    input("✖️KATA SANDI BERBEDA! GUNAKAN KATA SANDI YANG SAMA✖️")
            except: 
                print()
                input("✖️KATA SANDI BERBEDA! GUNAKAN KATA SANDI YANG SAMA✖️")
            
        email = input("Masukkan Email anda : ")
        f = open(f"{username}.txt","x") # -> create
        a = open(f"{username}_LIBRARY.txt","x") # -> Create untuk semua buku
        f = open(f"{username}.txt","w") # -> write 
    
        f.write(f"Nama User: {username}")  # -> Baris 1
        f.write(f"\nKata Sandi Akun: ")    # -> Baris 2
        f.write(f"\n{passw}")              # -> Baris 3
        f.write(f"\nEmail: ")
        f.write(f"\n{email}\n\n")
        f.close()
        os.system("cls")
        print()
        print("Mohon menunggu, pembuatan akun sedang diproses...")
        time.sleep(1.5)
        os.system("cls")
        print()
        print("=✅ AKUN BERHASIL DIBUAT ✅=")
        print()
        halaman()

    elif user == 2:
        os.system("cls")
        while True: # Input  Akun (log in)
            try:
                print("***🔓 LOG IN 🔓***")
                print()
                username1 = str(input("Masukkan Nama Akun : ")).upper()
                password1 = str(input("Masukkan Kata Sandi : "))           
                f = open(f"{username1}.txt","r")
                f.readline()
                f.readline()
                baris3 = f.readline().strip() # .strip() -> Membersihkan karakter whitespace di awal dan akhir string, TANPA mengubah string asli
                
                if data_username(username1) and password1 == baris3:
                # if data_username(username1) -> ini berbeda dengan yang buat akun, if True, karena akunnya harus sudah ada
                
                    # Keluar dari Looop
                    break
    


                else: 
                    input("🔴NAMA AKUN ATAU PASSWORD SALAH🔴")
                    os.system("cls")
                    
                    
            except: 
                print("🔴NAMA AKUN ATAU PASSWORD SALAH🔴")
                os.system("cls")
                
                

        
        while True: # Sudah Masuk Akun 

            while True: # Halaman Utama
                try:
                    os.system("cls")
                    print("📖"*11)
                    print(">>📚 PERPUSTAKAAN 📚<<")
                    print("📖"*11)
                    print("")
                    print("1. Pinjam Buku\n2. Pinjam Buku Secara Acak (Blind Book)\n3. Koleksi Buku\n4. Log Out")
                    print()
                    user = int(input("-> Pilih ( 1 / 2 / 3 / 4 ) : "))
                    print()
                    if user in [1,2,3,4] :
                        break
                    else:
                        input("✖️MASUKKAN BERUPA PILIHAN ( 1 / 2 / 3 / 4 )✖️")
                except ValueError: 
                    print()
                    input("✖️Masukkan Berupa Angka ( 1 / 2 / 3 / 4 )✖️")

            
            if user == 1:
                while True: # Pinjam Buku 
                    try:
                        os.system("cls")
                        print("="*32)
                        print("== KOLEKSI BUKU PERPUASTAKAAN ==")
                        print("="*32)
                        print()
                        num = 1
                        for a in nama_buku:
                            print(f"{num}. {a}")
                            num += 1

                        print()
                        pilih = int(input("-> Ketik Nomor Buku yang Ingin Dipinjam ( 1 / 2 / 3 /...) : "))

                        data = {
                            1: "The Cruel Prince",
                            2: "The Wicked King",
                            3: "The Queen of Nothing",
                            4: "Tuesdays with Morrie",
                            5 : "La La Land",
                            6 : "The Let Them Theory",
                            7: "The Mountain Is You",
                            8 : "Men Are From Mars, Women Are From Venus",
                            9 : "A Gentle Reminder",
                            10: "The Little Prince"
                            }

                        if pilih in data:
                            buku = data[pilih]
                            f = open(f"{username1}_LIBRARY.txt","a")
                            f.write(f"\nPinjam Buku: {buku}")
                            f.close()

                            data_perpus.append(buku)
                            print()
                            os.system("cls")
                            print("Peminjaman Buku Sedang Diproses...")
                            time.sleep(2)
                            os.system("cls")
                            print()
                            print(f"Buku {buku} Berhasil Masuk Ke Koleksi!✅")
                            print()
                            input("Ketuk ENTER untuk kembali ke halaman utama")
                            break
                        else: 
                            input("✖️ISI SESUAI PETUNJUK✖️")
                    except ValueError: 
                        input("ISI BERUPA ANGKA ( 1 / 2 / 3 / ...)")
             

                        
           

            elif user == 2: # Blind Book
                while True:
                    try: 
                        os.system("cls")
                        print("=== BLIND BOOK ===")
                        print()
                        print("1. 📗  2. 📕  3. 📙")
                        print()
                        pilih_buku = int(input("-> Pilih satu buku ( 1 / 2 / 3 ): "))

                        data1 = {
                            1: "48 Laws of Power",
                            2: "A Tale of Two Cities",
                            3: "Harry Potter and the Philosopher's Stone",
                            4: "The Alchemist",
                            5: "Act Like a Lady, Think Like a Man",
                            6: "The Lord of Rings",
                            7: "Harry Potter and the Philosopher's Stone",
                            8: "The Hobbit",
                            9: "Don Quixote",
                            10: "Dream of the Red Chamber",
                            11: "The Lion, the Witch and the Wardrobe",
                            12: "Charlotte's Web"

                        }

                        if pilih_buku == 1: # Blind book 1
                            a = random.randint(1,4)
                            buku1 = data1[a]
                            os.system("cls")
                            print("")
                            print("🎁Mohon untuk menunggu...")
                            time.sleep(2)
                            os.system("cls")
                            print()
                            print(f"🎁 Hore! Anda mendapatkan ✨ {buku1} ✨ 🎁")
                            print()
                            f = open(f"{username1}_LIBRARY.txt","a")
                            f.write(f"\nBlind Book: {buku1}")
                            print()
                            input("-> Tekan ENTER untuk kembali")
                            break

                        elif pilih_buku == 2: # blind book 2
                            a = random.randint(5,8)
                            buku1 = data1[a]
                            os.system("cls")
                            print()
                            print("🎁Mohon untuk menunggu...")
                            time.sleep(2)
                            os.system("cls")
                            print()
                            print()
                            print(f"🎁 Hore! Anda mendapatkan ✨ {buku1} ✨ 🎁")
                            print()
                            f = open(f"{username1}_LIBRARY.txt","a")
                            f.write(f"\nBlind Book: {buku1}")
                            print()
                            input("-> Tekan ENTER untuk kembali")
                            break

                        elif pilih_buku == 3: # blind book 3
                            a = random.randint(9,12)
                            buku1 = data1[a]
                            os.system("cls")
                            print()
                            print("🎁Mohon untuk menunggu... ")
                            time.sleep(2)
                            os.system("cls")
                            print()
                            print(f"🎁 Hore! Anda mendapatkan ✨ {buku1} ✨ 🎁")
                            print()
                            f = open(f"{username1}_LIBRARY.txt","a")
                            f.write(f"\nBlind Book: {buku1}")
                            print()
                            input("-> Tekan ENTER untuk kembali")
                            break

                        else:
                            input("✖️MASUKKAN ANGKA SESUAI PERINTAH✖️")

                    except ValueError:
                        input("✖️MASUKKAN BERUPA ANGKA 1/2/3✖️")
                        
            elif user == 3: # Lihat koleksi Buku
                while True:
                    try:
                        os.system("cls")
                        print(f">>🎒 KOLEKSI BUKU ANDA 🎒<<")
                        f = open(f"{username1}_LIBRARY.txt","r")
                        a = f.read()
                        print(a)
                        print()
                        input("-> Tekan ENTER untuk kembali")
                        break


                    except: print("✖️ MOHON UNTUK MENGISI SESUAI PERINTAH ✖️")

            elif user == 4: # log out
                os.system("cls")
                print("**🔐 LOG OUT 🔐**")
                print()
                print("Terimakasih telah mengunjungi perpustakaan digital!")
                time.sleep(1.3)
                break # Keluar dari loop, balik ke halaman utama (log in)

            
                    
           
                
                    
                        





    elif user == 3: #lupa password
        os.system("cls")
        while True:
            try:
                print("==🗝️ GANTI KATA SANDI 🗝️==")
                print()
                print("-> KETUK QUIT BILA INGIN KEMBALI KE HALAMAN UTAMA")
                print()
                username3 = str(input("Masukkan Nama Akun : ")).upper()

                if username3 == "QUIT" :
                    break
               
                elif data_username(username3):
                    email1 = str(input("Masukkan Email anda : "))
                    f = open(f"{username3}.txt","r")
                    f.readline()
                    f.readline()
                    f.readline()
                    f.readline()
                    baris5 = f.readline().strip()

                    if email1 == baris5 :
                        password_baru = str(input("Masukkan Password baru : "))
                        f = open(f"{username3}.txt","w")
                        f.write(f"Nama User: {username3}")
                        f.write(f"\nPassword: ")
                        f.write(f"\n{password_baru}")
                        f.write(f"\nEmail:")
                        f.write(f"\n{email1}")
                        f.close()
                        time.sleep(1)
                        os.system("cls")
                        print()
                        print()
                        input("🗝️✅ KATA SANDI BERHASIL DI UBAH ✅🗝️")
                        print()
                        break
                    else: 
                        input("🔴!EMAIL SALAH!🔴")
                        os.system("cls")
                        

                else: 
                    input("🔴USERNAME TIDAK DITEMUKAN!🔴")
                    os.system("cls")
                    

            except:
                print("hi")

        # os.system("cls")   
        # print()
        # input("TEKAN ENTER UNTUK KEMBALI KE HALAMAN UTAMA")   


    else: print()
        
    input()



    


