while True : # Harusnya True bukan true
  print ("="*26) #kurang tanda bintang *
  print ("======= Calculator ========") # Kurang tanda (")
  print ("="*26) # dibuat lebih simple
  print()
  input("Nama : ") # ganti input
  input("Kelas : ") # tambahin " 
  print()
  print ("1. Addition\n2. Subtraction\n3. Multiply\n4. Divide") # Salah symbol  " " dan dibuat lebih simple
  print ("="*26) # buat lebih simple
  x = int(input("What is Your First Number : ")) #kurang (

  z = int(input("What is Your Second Number : "))

  menu = (input("What the operation you want = ")) 

  if menu == "1" :
    Addition = x + z   # ganti " " dan z
    print("Your Addition result is ",Addition) # Hilangin sepasi, tambahin ,
  elif menu == "2" : # tanpa ' dan @
    Subtract = x - z
    print("Your subtract result is",Subtract) # Substract bukan subcribe
  elif menu == "3" : # ganti 3 bukan a
    Multiply = x * z # ganti x menjadi *, dan y menjadi z
    print ("Your Multiply result is",Multiply)
  elif menu == "4" : # me nu tidak di spasi (menu)
    Divide = x / z # y ganti menjadi z
    print ("Your Divide result is Divide",Divide) # tambahin varabel divide
  else :
    print("The menu that you choose is not available") # P tidak kapital, ddan tidak ada spasi

  retry = input("Do you want to calculate again (y/n) : ").lower() # tambahin .lower()
  if retry == "y" : # simbol " " salah
    import os #tambahin import os
    os.system("cls") # ganti jadi "cls"
  else:
    break #ganti jadi break


"""
Step by step for debugging =

1. find your error
2. try to figure out why that code cause a bug and what the effect for your program
3. find the solution and put explanation with #comment 
"""