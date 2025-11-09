
import random, os
totalBenarSalah = ""
benar = 0
salah = 0

os.system("cls")
print("-- Math Quiz --")
print("Opsi Pilihan :\n1. Easy\n2. Intermediate\n3. Hard")
print()

pilihanOpsi = int(input("Pilih Opsi (1/2/3/4) : "))

if pilihanOpsi == 1: #Easy
    for a in range(10):
        os.system("cls")
        print("="*4,"EASY","="*4)
        print()

        angkaPertama = random.randint(1,30)
        angkaKedua = random.randint(1,30)
        hasil = angkaPertama - angkaKedua
        print(angkaPertama,"-",angkaKedua)
        print()

        try: 
            jawaban = int(input("Masukkan Jawaban (dalam bentuk angka) : "))
            if jawaban == hasil:
                print()
                print("✅BENAR ✅")
                benar += 1

            else:
                print()
                print("❌SALAH❌")
                print("Jawaban yang tepat :",hasil)
                salah += 1
        except: 
            print("Mohon untuk memasukkan angka! ")
            salah += 1

        print()
        input("Tekan ENTER untuk melanjutkan quiz")
    
    os.system("cls")
    print()
    print("Total Benar dan Salah : \n","Benar :",benar,"\n","Salah :",salah)

elif pilihanOpsi == 2:
    for b in range(10):
        os.system("cls")
        print("="*4,"INTERMEDIATE","="*4)
        angkaPertama = random.randint(3,70)
        angkaKedua = random.randint(1,50)
        simbol = random.randint(1,2)
        if simbol == 1:
            print()
            print(angkaPertama,"-",angkaKedua)
            hasil = angkaPertama - angkaKedua
            
        elif simbol == 2:
            print()
            print(angkaPertama,"+",angkaKedua)
            hasil = angkaPertama + angkaKedua
        
        try:
            print()
            jawaban = int(input("Masukkan Jawaban (dalam bentuk angka) : "))
            if jawaban == hasil:
                print()
                print("✅BENAR ✅")
                benar += 1
            else:
                print()
                print("❌SALAH❌")
                print("Jawaban yang tepat :",hasil)
                salah += 1

        except:
            print("Masukkan angka!")
            salah += 1
        print()
        input("Tekan ENTER untuk melanjutkan quiz!")

    os.system("cls")
    print()
    print("Total Benar dan Salah : \n","Benar :",benar,"\n","Salah :",salah)

elif pilihanOpsi == 3:
    for c in range(10):
        os.system("cls")
        print("="*4,"HARD","="*4)
        print()
        angkaPertama = random.randint(11,80)
        angkaKedua = random.randint(5,80)
        simbol = random.randint(1,3)
        if simbol == 1:
            print(angkaPertama,"-",angkaKedua)
            hasil = angkaPertama - angkaKedua
        elif simbol == 2:
            print(angkaPertama,"+",angkaKedua)
            hasil = angkaPertama + angkaKedua
        elif simbol == 3:
            print(angkaPertama,"x",angkaKedua)
            hasil = angkaPertama * angkaKedua

        try:
            print()
            jawaban = int(input("Masukkan jawaban (dalam bentuk angka) : "))
            if jawaban == hasil:
                print("✅BENAR ✅")
                benar += 1
            else:
                print()
                print("❌SALAH❌")
                print("Jawaban yang tepat :",hasil)
                salah += 1
        except:
            print("Masukkan angka!")
            salah += 1
        print()
        input("Tekan ENTER untuk melanjutkan quiz!")

    os.system("cls")
    print()
    print("Total Benar dan Salah : \n","Benar :",benar,"\n","Salah :",salah)

else:
    print("Masukkan sesuai opsi yang tersedia!")






        




        

        

        
    









