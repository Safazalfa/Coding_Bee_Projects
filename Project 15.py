"""
1. ada nama barang
2. jumlah barang (dirandom)
3. harga barang
4.
"""
import random, os, time

gudang = [["Chocochips","Pocky","Beng Beng","Kinderjoy","Lays","Seaweed MamaSuka"],[20000,8000,3000,15000,11000,5000],[random.randint(5,10),random.randint(5,10),random.randint(5,15),random.randint(5,10),random.randint(5,10),random.randint(5,10)]]

def stok_terbaru():
    n = 1
    for a in gudang[0]: #Tampilan stock
        print(f"{n}. {a} (Stock : {gudang[2][n-1]})\nHarga : Rp. {gudang[1][n-1]}")
        print()                     # ada [n-1] supaya index1D nya kebaca
        n += 1
    print()

def update():
    os.system("cls")
    print()
    print()
    print("Memperbarui Stok...")
    time.sleep(1.8)
    os.system("cls")
    stok_terbaru()
    print()
    input("💠Tekan ENTER untuk kembali 💠")

def salah():
    print("❌MOHON UNTUK MENGISI KOLOM SESUAI PERINTAH❌")
    input("Tekan ENTER untuk mengulang!")
    os.system("cls")
    stok_terbaru()

while True:
    os.system("cls")
    print()
    print("----☀️=== Toko Pagi ===☀️----")
    print()
    print()
    print()
    print(f"Opsi Pilihan :\n1. Lihat Gudang\n2. Ubah Gudang\n3. Tambah Gudang\n4. Hapus Gudang ")
    print()
    pilih = int(input("Pilih (1-4) : "))
    
    if pilih == 1:
        os.system("cls")
        stok_terbaru()

        input("💠Tekan ENTER untuk kembali💠")
            
    elif pilih == 2:

        os.system("cls")
        stok_terbaru()
        while True:
            try:
                ganti = int(input(f"Nomor yang ingin diganti (1-{len(gudang[0])}): "))  # Used len() for dynamic range
                nama = str(input("Nama produk baru yang ingin diganti: "))
                gudang[0][ganti-1] = nama # Update Nama Barang
                #    [index2D][index1D]  
                break # Keluar dari loop kalau berhasil
            except: salah()

        while True:
            try:
                stok = int(input("Jumlah Stok Barang Baru: ")) #dijadiiin int
                gudang[2][ganti - 1] = stok # Update Jumlah Stok
                break 
            except: salah()


        while True:
            try:
                harga = int(input("Harga Barang Baru: "))
                gudang[1][ganti-1] = harga # Update Harga Barang Baru
                break
            except: salah()
        
        update()
    
    elif pilih == 3:
        os.system("cls")
        stok_terbaru()
        print(f"Masukkan produk ke-{len(gudang[0]) + 1 }")
        tambah = str(input("Masukkan Nama Produk Baru : "))
        
        while True:
            try:
                harga = int(input("Masukkan Harga: "))
                break # Supaya Lanjut (Jika benar)
            except: salah()
        
        while True:
            try:
                jumlah = int(input("Masukkan jumlah stok barang: "))
                break
            except: salah()
        
        gudang[0].append(tambah)
        gudang[1].append(harga)
        gudang[2].append(jumlah)

        update()

    elif pilih == 4:
        os.system("cls")
        stok_terbaru()
        
        while True:
            try:
                hapus = int(input(f"Pilih Produk yang Ingin dihapus (1-{len(gudang[0])}): "))
                gudang[0].pop(hapus-1)
                gudang[1].pop(hapus-1)
                gudang[2].pop(hapus-1)
                break
            except: salah()
        
        update()
    else: 
        print()
        print("❌Masukkan nomor sesuai instruksi!❌")
    
    input() # Harus pakai input supaya ga langsung ke refresh 

    


