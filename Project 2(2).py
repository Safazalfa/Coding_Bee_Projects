

print()
print()
print()
pin = 1234567
print("="*15,"KEDAI TAHU BU RINI","="*15)
print()
print("Selamat datang di Kedai Tahu Bu Rini. Kami menjual dua varian rasa tahu, yaitu tahu goreng dan tahu isi. Sebelum berbelanja mohon mengisi nomor telepon di kolom yang disediakan")
print()
nomorTelp = input("Nomor telpon : ")
rasa = str(input("Saya ingin membeli (tahu goreng/tahu isi) : "))
print()
if rasa == "tahu goreng" :
    rasa = str(input("Baik tahu goreng, untuk tahu goreng tersedia rasa original dan goreng crispy : "))

    if rasa == "original" :
        jumlah = int(input("Baik, tahu goreng original, silahkan isi banyak tahu yang ingin dibeli : "))
        if jumlah > 10 :
            pembayaran = str(input("Karena pembelian lebih dari 10 pcs, anda mendapatkan diskon 10%, untuk proses pembayaran mau melalui debit / cash? : "))

            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil")
                else: print("Ooops! Pembayaran gagal")
            if pembayaran == "cash" :
                print("berikut tagihan sebesar Rp. 10.000")
                bayar = int(input("Masukkan uang anda : "))
                if bayar > 10000 :
                    print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                elif bayar == 10000 :
                    print("pembayaran berhasil!")
                elif bayar < 10000 :
                    print("pembayaran gagal!")
                else : print("pembayaran gagal!")

        if jumlah < 10 :
            pembayaran = str(input("Baik, untuk proses pembayaran mau melalui debit / cash : "))

            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("pembayaran berhasil")
                else : print("Pembayaran gagal!")
            if pembayaran == "cash" :
                print("berikut total belanja sebesar Rp. 4.000")
                bayar = int(input("Masukkan uang anda : "))
                if bayar > 4000 :
                    print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                elif bayar == 4000 :
                    print("pembayaran berhasil!")
                elif bayar < 4000 :
                    print("pembayaran gagal!")
                else : print("Pembayaran gagal!")

        if jumlah == 10 :
            pembayaran = str(input("Baik, untuk proses pembayaran mau melalui debit / cash : "))

            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("pembayaran berhasil")
                else : print("Pembayaran gagal!")
            if pembayaran == "cash" :
                print("berikut total belanja sebesar Rp. 4.000")
                bayar = int(input("Masukkan uang anda : "))
                if bayar > 4000 :
                    print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                elif bayar == 4000 :
                    print("pembayaran berhasil!")
                elif bayar < 4000 :
                    print("pembayaran gagal!")
                else : print("Pembayaran gagal!")

        




    
    if rasa == "goreng crispy" :
        jumlah = int(input("Baik tahu goreng crispy mau berapa banyak? : "))
        if jumlah > 10 :
            pembayaran = str(input("Hore! anda mendapatkan diskon sebesar 12%, untuk pembayaran mau melalui debit / cash? : "))
            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil")
                else : print("Oops, pembayaran gagal!")
            if pembayaran == "cash" :
                print("Berikut tagihannya sebesar Rp. 6.000")
                bayarCash = int(input("Masukkan nominal uang anda : "))
                if bayarCash == 6000 :
                    print("Hore! Pembayaran berhasil! Silahkan menikmati")
                elif bayarCash > 6000 :
                    print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                elif bayarCash < 6000 :
                    print("Pembayaran gagal!")
                else : print("Pembayaran gagal!")
        if jumlah < 10 :
            pembayaran = str(input("Baik, untuk proses pembayaran mau melalui debit / cash : "))

            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("pembayaran berhasil")
                else : print("Pembayaran gagal!")
            if pembayaran == "cash" :
                print("berikut total belanja sebesar Rp. 4.000")
                bayar = int(input("Masukkan uang anda : "))
                if bayar > 4000 :
                    print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                elif bayar == 4000 :
                    print("pembayaran berhasil!")
                elif bayar < 4000 :
                    print("pembayaran gagal!")
                else : print("Pembayaran gagal!")

        if jumlah == 10 :
            pembayaran = str(input("Karena pembelian lebih dari 10 pcs, anda mendapatkan diskon 10%, untuk proses pembayaran mau melalui debit / cash? : "))

            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil")
                else: print("Ooops! Pembayaran gagal")
            if pembayaran == "cash" :
                print("berikut tagihan sebesar Rp. 10.000")
                bayar = int(input("Masukkan uang anda : "))
                if bayar > 10000 :
                    print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                elif bayar == 10000 :
                    print("pembayaran berhasil!")
                elif bayar < 10000 :
                    print("pembayaran gagal!")
                else : print("pembayaran gagal!")

        

                            

if rasa == "tahu isi" :
    isiApa = str(input("Baik, tahu isi, mau isi sayur udang atau sayur sosis? : "))
    if isiApa == "sayur udang" :
        jumlah = int(input("Baik, sayur udang mau isi berapa? : "))
        if jumlah > 10 :
            pembayaran = str(input("Hore! Anda mendapatkan diskon sebesar 15%, untuk pembayaran mau melalui debit / cash? "))
            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil!")
            else : ("Ooops! pembayaran gagal!")
            if pembayaran == "cash" :
                    print("Berikut total belanja sebesar Rp. 5.500")
                    bayarCash = (int(input("Masukkan nominal uang anda : ")))
                    if bayarCash == 5500 :
                        print("Pembayaran berhasil")
                    if bayarCash > 5500 :
                        print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                    if bayarCash < 5500 :
                        print("Pembayaran gagal!")
        if jumlah < 10 :
            pembayaran = str(input("Pembayaran mau melalui debit / cash? "))
            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil!")
            else : ("Ooops! pembayaran gagal!")
            if pembayaran == "cash" :
                    print("Berikut total belanja sebesar Rp. 5.500")
                    bayarCash = (int(input("Masukkan nominal uang anda : ")))
                    if bayarCash == 5500 :
                        print("Pembayaran berhasil")
                    if bayarCash > 5500 :
                        print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                    if bayarCash < 5500 :
                        print("Pembayaran gagal!")
        if jumlah == 10 :
            pembayaran = str(input("Hore! Anda mendapatkan diskon sebesar 15%, untuk pembayaran mau melalui debit / cash? "))
            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil!")
            else : ("Ooops! pembayaran gagal!")
            if pembayaran == "cash" :
                    print("Berikut total belanja sebesar Rp. 5.500")
                    bayarCash = (int(input("Masukkan nominal uang anda : ")))
                    if bayarCash == 5500 :
                        print("Pembayaran berhasil")
                    if bayarCash > 5500 :
                        print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                    if bayarCash < 5500 :
                        print("Pembayaran gagal!")
        
        
                          
    if isiApa == "sayur sosis" :
        jumlah = int(input("Baik, sayur sosis mau isi berapa? : "))
        if jumlah > 10 :
            pembayaran = str(input("Hore anda mendapatkan potongan sebesar 16%, untuk pembayaran mau melalui cash / debit? : "))
            if pembayaran == "debit" :
                pin_user = int(input("masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil")
                else : print("oops pembayaran gagal!")
            if pembayaran == "cash":
                uang = int(input("Untuk total yang dibeli adalahRp. 15.500, silahkan masukkan nominal uang anda : "))
                if uang == 15500 :
                    print("Pembayaran berhasil!")
                elif uang > 15500 :
                    print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                elif uang < 1550 :
                    print("Pembayaran gagal!")
                else : print("Pembayaran gagal!")
        if jumlah < 10 :
            pembayaran = str(input("Hore! Anda mendapatkan diskon sebesar 15%, untuk pembayaran mau melalui debit / cash? "))
            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil!")
            else : ("Ooops! pembayaran gagal!")
            if pembayaran == "cash" :
                    print("Berikut total belanja sebesar Rp. 5.500")
                    bayarCash = (int(input("Masukkan nominal uang anda : ")))
                    if bayarCash == 5500 :
                        print("Pembayaran berhasil")
                    if bayarCash > 5500 :
                        print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                    if bayarCash < 5500 :
                        print("Pembayaran gagal!")
        if jumlah == 10 :
            pembayaran = str(input("Hore! Anda mendapatkan diskon sebesar 15%, untuk pembayaran mau melalui debit / cash? "))
            if pembayaran == "debit" :
                pin_user = int(input("Silahkan masukkan PIN debit anda : "))
                if pin_user == pin :
                    print("Pembayaran berhasil!")
            else : ("Ooops! pembayaran gagal!")
            if pembayaran == "cash" :
                    print("Berikut total belanja sebesar Rp. 5.500")
                    bayarCash = (int(input("Masukkan nominal uang anda : ")))
                    if bayarCash == 5500 :
                        print("Pembayaran berhasil")
                    if bayarCash > 5500 :
                        print("Pembayaran berhasil! Sisa uang akan dikirim ke nomor Gopay","(",nomorTelp,")")
                    if bayarCash < 5500 :
                        print("Pembayaran gagal!")

else : print("Isi varian yang tersedia")
        
        
print()
print()                          
print("="*17,"TERIMAKASIH","="*17)


    
# print()
# print()
# print()
# pin = 1234567
# rasa_pembeli = "original"
# print("Penjual : Selamat sore, selamat datang di Kedai Tahu Bu Reno, bisa dibantu? Kami menjual tahu goreng dan tahu isi")
# print()
# rasa = str(input("Pembeli : Saya ingin membeli "))
# if rasa == "tahu goreng" :
#     original = str(input("Baik ibu, tahu goreng ya, mau yang original atau yang goreng crispy? "))
#     if rasa_pembeli == original :
#         pembayaran = str(input("Baik, original ya bu, pembayarannya mau cash / debit ?"))
#     if pembayaran == "debit" :
#         pin_user = int(input("Silahkan masukkan PIN debit anda : "))
#         if pin_user == pin :
#             print("Pembayaran berhasil")
#         else: print("Ooops! Pembayaran gagal")
#     if pembayaran == "cash" :
#         pin_user = str(input("Berikut tagihannya"))



