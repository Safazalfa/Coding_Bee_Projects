#PROJECT
# Multiple Star
# ketika user input symbol : 🔥
# berapa banyak yang ingin di tampilkan : (contoh 3)
#🔥
#🔥🔥
#🔥🔥🔥

# for _ in range(1,5): #nilai maksimum tidak dihitung 
#     print("Hello")

# # ATAU

# for a in range(5):  
#     print(a,"Hello")
# # start dari 0 s/d 4
# for a in range(1,5):
#     print(a,"Hello") 
# # start dari 1 s/d 4
# user = 5
# for a in range(1,user+1):
#     print("hello")
#     #Hasil sesuai yang user minta

print("="*10,"Multiple Star Project","="*10)
    #untuk meminta simbol
simbol = str(input("Silahkan masukkan simbol yang ingin ditampilkan : "))
    #untuk jumlah simbol
banyakSimbol = int(input("Silahkan masukkan jumlah simbol yang ingin ditampilkan : "))

for a in range(1,banyakSimbol+1):
    print(a*simbol)