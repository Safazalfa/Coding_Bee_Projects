angka1 = float(input("Input Angka Pertama : "))
symbol = str(input("Input Symbol [ + (addition), - (substraction), / (Division), X(Multiplication), ** (Exponentiation, % (Modulus) ] : ")).lower()
angka2 = float(input("Input Angka Kedua : "))

if symbol == "+" :
    print("Hasil : ",angka1 + angka2)
elif symbol == "-":
    print("Hasil : ",angka1 - angka2)
elif symbol == "X":
    print("Hasil : ",angka1 * angka2  )
elif symbol == "/":
    print("Hasil :",angka1 / angka2)
elif symbol == "%":
    print("Hasil : ",angka1 % angka2)
elif symbol == "**":
    print("Hasil :",angka1,"^",angka2," : ",angka1 ** angka2)
else : print("Masukkan symbol yang tersedia")

# hasil   = angka1 + angka2
    # print(f"Hasilnya adalah = {tambah}")

# a = "mobil"
# b = "kucing"
# user = str(input("Masukkan nama hewan : "))
# perubahan = user.lower()

# if user == "gajah":
#     pass

