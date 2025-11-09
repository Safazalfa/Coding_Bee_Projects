import tkinter as tk

def tampilan(orang):
    window = tk.Tk()
    window.title("coba")
    window.geometry("300x300")
    window.resize(False,False)
    baris = tk.Label(text=orang)
    baris.pack()

    window.mainloop()

nama = "jason"
tampilan(nama)

