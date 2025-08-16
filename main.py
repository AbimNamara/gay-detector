import random  # Import modul random
# Kenapa? → Karena kita butuh angka acak untuk menentukan posisi X (supaya game tidak bisa ditebak dan lebih seru)


# ===============================
# Bagian Sambutan Awal
# ===============================
welcome_message = "WELCOME STRANGER"  # Variabel string untuk menyimpan pesan sambutan
# Kenapa string biasa? → Karena kita hanya butuh teks tetap (tidak berubah-ubah)


print("######################")  # Print garis pagar sebagai dekorasi
print(f"## {welcome_message} ##")  
# Kenapa pakai f-string? → Supaya bisa langsung memasukkan isi variabel ke dalam teks.
# Kalau tanpa f-string, kita harus pakai concatenation (misalnya "## " + welcome_message + " ##") → lebih ribet.
print("######################")  # Garis penutup dekorasi


# ===============================
# Input Nama Pemain
# ===============================
user_name = input("What Is Your Name: ")  
# Kenapa pakai input()? → Karena kita butuh interaksi dengan user (biar game terasa personal).
# Hasil input default berupa string, cocok untuk nama.


# Menyapa pemain
print(f'''
      Hello {user_name}! Look at this
       |_| |_| |_| |_|
      ''')  
# Kenapa pakai ''' ''' (triple quote)? → Supaya bisa mencetak teks multi-baris dengan rapi tanpa harus menambah "\n" di setiap baris.


# ===============================
# Loop Utama Game
# ===============================
while True:  
    # Kenapa pakai while True? → Supaya game bisa berulang terus (infinite loop) 
    # dan hanya berhenti kalau user memilih keluar (dengan perintah break).
    

    x_position = random.randint(1, 4)  
    # Kenapa randint(1,4)? → Kita mau posisi X hanya ada di kotak 1 sampai 4.
    # Jadi komputer akan memilih angka acak antara 1–4 (inklusif).
    

    # ===============================
    # Pemain Menebak
    # ===============================
    pilihan_user = int(input("Where is the x??? IF YOU WRONG, YOU ARE GAY  [1 / 2 / 3 / 4] "))
    # Kenapa pakai int()? → Karena input() selalu menghasilkan string,
    # sedangkan kita ingin membandingkan dengan angka acak (x_position).
    # Kalau tidak diubah ke int, perbandingan "2" == 2 akan error (string ≠ integer).


    # ===============================
    # Konfirmasi Jawaban
    # ===============================
    konfirmasi = input(f"Are you sure {pilihan_user} ???? (y/n)")  
    # Kenapa f-string? → Supaya angka tebakan pemain langsung ditampilkan dalam pertanyaan konfirmasi.
    print()

    # Logika konfirmasi pakai if-elif-else
    if konfirmasi.lower() == "n":  
        # Kenapa .lower()? → Supaya input tidak peka huruf besar/kecil (contoh: "N" tetap dihitung sama dengan "n").
        print("not sure??? try again!")
        continue  
        # Kenapa continue? → Supaya langsung kembali ke awal loop (while True) 
        # tanpa lanjut ke kode di bawahnya. Berguna untuk mengulang tebak.


    elif konfirmasi.lower() == "y":
        # Kalau pemain yakin (y), maka cek apakah tebakan benar
        if pilihan_user == x_position:
            print(f"Correct!!! but {user_name}, you still gay")  
            # Kenapa f-string? → Supaya pesan bisa menampilkan nama pemain langsung.
        else:
            print(f"{user_name}, YOU'RE GAY")  
            # Kalau salah → tampilkan pesan salah
    else:
        # Kalau user input selain "y" atau "n"
        print("just answer my question!!! try again!")
        continue  
        # Kenapa continue lagi? → Supaya balik ke awal loop, tidak lanjut ke bawah.


    # ===============================
    # Tanya Apakah Mau Main Lagi
    # ===============================
    lanjut = input("Do you want to play again? (y/n): ")
    if lanjut.lower() != "y":  
        # Kalau input bukan "y" → anggap user tidak mau main lagi
        print("Thanks for playing, goodbye!")
        break  
        # Kenapa break? → break menghentikan loop while True, sehingga program selesai.
