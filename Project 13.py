

import os
kelas_mawar = ["Upin","Mail","Susanti","Rosi","Jarjit","Budi","Susi","Opi"]
kelas_melati = ["Ipin","Mei Mei","Agus","Nabila","Cepi","Rusdi","Abdul","Yanto"]
password = 4321

while True:
    os.system("cls")  #Halaman Utama
    print("--=--","Sekolah Tadika Mesra","--==--")
    print("⚠️HALAMAN INI HANYA DAPAT DIAKSES OLEH PENGURUS SEKOLAH⚠️")
    print()
    a = int(input("Masukkan katasandi: "))
    if a == password :
        
        os.system("cls")
        print("--=--"*2,"SEKOLAH TADIKA MESRA","--==--"*2)
        print()
        print("1. Lihat Susunan Murid\n2. Ganti Murid\n3. Tambah Murid")
        try: 
            user = int(input("Pilih ( 1 / 2 / 3) : "))
        except ValueError: print("Masukkan Angka yang Tersedia (1 / 2)")

        if user == 1 : # User pilih "Lihat Susunan Murid"
            os.system("cls")
            print("Kelas :\n1. Kelas Mawar\n2. Kelas Melati")
            try:
                pilih_kelas = int(input("Pilih Kelas ( 1 / 2 ) : "))
                if pilih_kelas == 1: #User pilih "Kelas Mawar"
                    os.system("cls")
                    num = 1
                    for a in kelas_mawar:
                        print()
                        print(num,a)
                        num += 1
                    
                    print()
                    input("Tekan ENTER untuk kembali")
                

                elif pilih_kelas == 2 : #User Pilih "Kelas Melati"
                    os.system("cls")
                    num = 1
                    for a in kelas_melati:
                        print()
                        print(num,a)
                        num += 1
                        
                    print()
                    input("Tekan ENTER untuk kembali")

                else: print("Isi sesuai opsi yang tersedia!")
            except ValueError: print("Masukkan Pilihan 1 atau 2!")
            
        elif user == 2 : # Ganti Susunan Murid
            os.system("cls")
            print("--==Nama Seluruh Murid==--")
            print()
            num = 1
            for a in kelas_mawar: # for in program, 
                print(num,a)
                num += 1
            for a in kelas_melati:
                print(num,a)
                num += 1

            try:
                ubah_murid = int(input("Murid yang ingin diubah (Masukkan nomor absen murid) : "))
                if ubah_murid < len(kelas_mawar)+1: #8 < 10 
                    nama_baru = str(input("Nama baru murid : "))
                    ubah = kelas_mawar[ubah_murid - 1] = nama_baru
                    num = 1
            
                    for a in kelas_mawar :
                        print(num,a)
                        num += 1

                elif ubah_murid  > len(kelas_mawar):
                    if ubah_murid < len(kelas_melati)+len(kelas_mawar)+1:
                        nama_baru = str(input("Masukkan nama baru: "))
                        ubah = kelas_melati[ubah_murid - len(kelas_mawar) - 1] = nama_baru
                        num = 1
                        for a in kelas_melati:
                            print(num,a)
                            num += 1
                    
                else: print("Masukkan Nomor Absen!")

            except ValueError:
                print("Input harus berupa angka!")

            input("\nTekan ENTER untuk kembali")

        elif user == 3:
            os.system("cls")
            print("Kelas :\n1. Kelas Mawar\n2. Kelas Melati")
        
            pilih_kelas = int(input("Pilih Kelas ( 1 / 2 ) : "))
            if pilih_kelas == 1: #User pilih "Kelas Mawar"
                os.system("cls")
                num = 1
                for a in kelas_mawar:
                    print()
                    print(num,a)
                    num += 1
                tambah_murid = input("Masukkan Nama Murid Baru : ")
                os.system("cls")
                print("--== Kelas Mawar ==--")
                kelas_mawar.append(tambah_murid)

                num = 1
                for a in kelas_mawar:
                    print(num,a)
                    num += 1

            elif pilih_kelas == 2:
                os.system("cls")
                num=1
                for a in kelas_melati:
                    print()
                    print(num,a)
                    num += 1
                tambah_murid = input("Masukkan Nama Murid Baru : ")
                os.system("cls")
                print("--== Kelas Melati ==--")
                kelas_melati.append(tambah_murid)

                num = 1
                for a in kelas_melati:
                    print(num,a)
                    num += 1

                print()
                input("Tekan ENTER untuk kembali")
            

            elif user == 2 : #User Pilih "Kelas Melati"
                os.system("cls")
                num = 1
                for a in kelas_melati:
                    print()
                    print(num,a)
                    num += 1
                        

            
        else: print("Katasandi salah!")

 




