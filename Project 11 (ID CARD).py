"""
def judul(nama,hubungan):
    global a 
    global ubah 

    ubah = nama + "Coding Bee"
    a = 10 # Set Local Variable

    print("="*8)
    print("===JUDUL===")
    print("="*8)
    print(nama + "Coding Bee")

judul("AYAM","Teman")
print(a)
print(ubah)

def judul(nama):
    global a # untuk mengeluarkan variabel, harus diubah dari local variabel ke global a
    a = 10
    print("="*8)
    print("===JUDUL===")
    print("="*8)
    print(nama + "Coding Bee")

# untuk menampilkan a, harus tetep pakai judul()
judul(input("Masukkan nama : "))
print(a)
"""

# ID Card Generator
#SIM nama, tgl lahir, gol darah, jenis kelamin, alamat, pekerjaan
#agama, status perkawinan, kewarganegaraan
#BPJS / KIS nama ,a alamat, tanggal lahir, faskes 1 (puskesmas)

import os,time



def sim(nama,tanggal_lahir,goldar,jenisKel,alamat,pekerjaan):
    print("---===SURAT IZIN MENGEMUDI===---")
    
    print("Nama Penduduk:" + nama)
    print("Tanggal Lahir:" + tanggal_lahir)
    print("Jenis Kelamin:" + jenisKel)
    print("Alamat :" + alamat)
    print("Golongan Darah:" + goldar)
    print("Pekerjaan :" + pekerjaan)
    
def kis(nama,tanggal_lahir,goldar,jenisKel,alamat,faskes):
    print("---===Kartu Indonesia Sehat===---")
    
    print("Nama Penduduk:" + nama)
    print("Tanggal Lahir:" + tanggal_lahir)
    print("Jenis Kelamin:" + jenisKel)
    print("Golongan Darah:" + goldar)
    print("Alamat :" + alamat)
    print("Faskes :" + faskes)

def ktp(nama,tanggal_lahir,goldar,jenisKel,alamat,agama,statusPer):

    print("---===Kartu Tanda Penduduk===---")

    print("Nama Penduduk:" + nama)
    print("Tanggal Lahir:" + tanggal_lahir)
    print("Alamat :" + alamat)
    print("Golongan Darah:" + goldar)
    print("Jenis Kelamin:" + jenisKel)
    print("Agama :" + agama)
    print("Status Perkawinan:" + statusPer)

os.system("cls")
print("Opsi Pembuatakan Kartu Identitas :\n1. KTP (Kartu Tanda Penduduk)\n2. SIM (Surat Izin Mengemudi)\n3. KIS (Kartu Indonesia Sehat)")
print()
pilih_opsi = int(input("Pilih opsi yang tersedia (1/2/3) : "))

#nama,tanggal_lahir,goldar,jenisKel,alamat,agama,statusPer
if pilih_opsi == 1:
    os.system("cls")
    print("Mohon Untuk Mengisi Biodata Anda!")
    a = input("Nama Lengkap : ")
    b = input("Tempat Tanggal Lahir : ")
    c = input("Golongan Darah : ")
    d = input("Jenis Kelamin : ")
    e = input("Alamat : ")
    f = input("Agama : ")
    g = input("Status Pernikahan : ")
    
    os.system("cls")
    time.sleep(1.5)
    ktp(a,b,c,d,e,f,g)

#nama,tanggal_lahir,goldr,jenisKel,alamat,pekerjaan
elif pilih_opsi == 2:
    os.system("cls")
    print("Mohon Untuk Mengisi Biodata Anda!")
    a = input("Nama Lengkap : ")
    b = input("Tempat Tanggal Lahir (tanggal/bulan/tahun) : ")
    c = input("Golongan Darah : ")
    d = input("Jenis Kelamin : ")
    e = input("Masukkan Alamat : ")
    f = input("Pekerjaan : ")
    
    os.system("cls")
    time.sleep(1.5)
    sim(a,b,c,d,e,f)

# nama,tanggal_lahir,goldar,jenisKel,alamat,faskes
elif pilih_opsi ==3:
    os.system("cls")
    print("Mohon Untuk Mengisi Biodata Anda!")
    a = input("Nama Lengkap : ")
    b = input("Tempat Tanggal Lahir : ")
    c = input("Golongan Darah : ")
    d = input("Jenis Kelamin : ")
    e = input("Alamat : ")
    f = input("Faskes : ")

    os.system("cls")
    time.sleep(1.5)
    kis(a,b,c,d,e,f)


else: print("Isi Opsi Yang Tersedia!")


