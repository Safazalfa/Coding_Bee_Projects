"""
user = "AYU"
f = open(f"{user}.txt","x")
f.close()

"""
import os,time

def header():
    print()
    print("---=== KELURAHAN  ==---")
    print()

def kartu(nama,tanggal_lahir,goldar,jenisKel,alamat,agama,statusPer,judul):
#         ↑     ↑              ↑       ↑         ↑       ↑      ↑          ↑
#         Parameter 1-8 (placeholder untuk menerima data)
#         Parameter = Penerima data

    f = open(f"{nama}.txt","x") # -> create
    f = open(f"{nama}.txt","w") # -> write 

  
    f.write(f"{judul}\n") # judl berisi nilai dari opsi
    
    f.write(f"\nNama Penduduk:{nama}")
    f.write(f"\nTanggal Lahir:{tanggal_lahir}")
    f.write(f"\nAlamat :{alamat}")
    f.write(f"\nGolongan Darah: {goldar}")
    f.write(f"\nJenis Kelamin:  {jenisKel}")
    f.write(f"\nAgama : {agama}")
    f.write(f"\nStatus Perkawinan:  {statusPer}")
    f.close()
    # return nama, tanggal_lahir, goldar,jenisKel,alamat,agama,statusPer #untuk mengembalikan sebuah nilai

os.system("cls")
while True: 
    while True:
        try:
            header()
            print("1. Kartu Tanda Penduduk (KTP)\n2. Surat Izin Berkendara (SIM)\n3. Badan Penyelenggara Jaminan Sosial")
            print()
            print("💠Pilih Kartu yang Ingin Dibuat (1-3)💠")
            print()
            pilih = int(input("Pilih : "))
            if pilih == 1 or pilih == 2 or pilih == 3:
                break
            else:
                print("Silahkan Pilih 1 / 2 / 3")
        except: 
            print("Silahkan Pilih 1 / 2 / 3")
            os.system("cls")

    if pilih == 1:
        os.system("cls")
        opsi = "--==Kartu Data Penduduk==--"
        print(opsi)
        print()
        
    elif pilih == 2:
        os.system("cls")
        opsi = "--==Surat Izin Mengemudi==--"
        print(opsi)
        print()
        while True:
            try:
                print("1. Surat Izin Mengemudi (A)\n2. Surat Izin Mengemudi (B)\n3. Surat Izin Mengemudi (C)")
                print("💠Pilih Jenis Surat yang Ingin Dibuat (1-3)💠")
                usersim = int(input("Pilih : "))
                if usersim == 1 or usersim == 2 or usersim == 3:
                    break
                else:
                    print("Silahkan Pilih 1 / 2 / 3")
            except: 
                print("Silahkan Pilih 1 / 2 / 3")
            
        if usersim == 1:
            opsi= "--== Surat Izin Mengembudi A (Mobil) ==--"
            
        elif usersim == 2:
            opsi= "--== Surat Izin Mengemudi B (Mobil Besar) ==--"
            
        elif usersim == 3:
            opsi= "--== Surat Izin Mengemudi C (Motor)"
                
        else: print("Mohon Isi Sesuai Perintah")

    elif pilih ==3:
        os.system("cls")
        opsi = "--==Badan Penyelenggara Jaminan Sosial==--"
        print(opsi)
        print()
    
    else: print("")
    # print(opsi)
    
    a = input("Nama Lengkap : ")
    b = input("Tempat Tanggal Lahir : ")
    c = input("Golongan Darah : ")
    d = input("Jenis Kelamin : ")
    e = input("Alamat Tempat Tinggal : ")
    f = input("Agama : ")
    g = input("Status Perkawinan : ")
    

    os.system("cls")
    print()
    print()
    print("Kartu Sedang Diproses...")
    time.sleep(1.8)
    os.system("cls")
    
    kartu(a,b,c,d,e,f,g,opsi)
#     ↑  ↑  ↑  ↑  ↑  ↑  ↑  ↑
#     Argumen 1-8 (data aktual yang dikirim)
#     Argumen = Pengirim data

    print()
    print("Kartu Berhasil Dibuat!")

   
    input()
    
    

# a → nama
# b → tanggal_lahir
# c → goldar
# d → jenisKel
# e → alamat
# f → agama
# g → statusPer
# opsi → judul 

