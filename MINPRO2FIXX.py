# Nama : Charist Evlyn Myscha Rerung
# NIM  : 2509116102
# Praktikum DDP Sistem Informasi C

pendonor = []

#Create
def tambah():
    try:
        nama = input("Nama: ")
        umur = int(input("Umur: "))
        berat = int(input("Berat (Kg): "))
        gol = input("Golongan darah (A/B/AB/O): ")  
        if umur >= 17 and berat >= 45:
            status = "Layak"
        else:
            status = "Belum layak"
        pendonor.append({"nama": nama, "umur": umur, "berat": berat, "golongan": gol, "status": status})
        print("yeayy data berhasil ditambah!\n")
    except ValueError:
        print("Input salah eee!\n")

#Read
def lihat():
    if not pendonor:
        print("Belum ada data sayyy!\n")
    else:
        nomor = 1
        for d in pendonor:
            print(f"{nomor}. {d['nama']} | {d['umur']} th | {d['berat']} Kg | {d['golongan']} | {d['status']}")
            nomor += 1
        print()

#Update
def update():
    lihat()
    try:
        pilih_nomor = int(input("Pilih nomor: ")) - 1
        pendonor[pilih_nomor]["nama"] = input("Nama baru: ") or pendonor[pilih_nomor]["nama"]
        pendonor[pilih_nomor]["umur"] = int(input("Umur baru: ") or pendonor[pilih_nomor]["umur"])
        pendonor[pilih_nomor]["berat"] = int(input("Berat baru: ") or pendonor[pilih_nomor]["berat"])
        pendonor[pilih_nomor]["golongan"] = input("Golongan baru: ") or pendonor[pilih_nomor]["golongan"]
        if pendonor[pilih_nomor]["umur"] >= 17 and pendonor[pilih_nomor]["berat"] >= 45:
            pendonor[pilih_nomor]["status"] = "Layak"
        else:
            pendonor[pilih_nomor]["status"] = "Belum layak"
        print("yeayy data berhasil diupdate!\n")
    except ValueError:
        print("Nomor tidak valid bray!\n")

#Delete
def hapus():
    lihat()
    try:
        pilih_nomor = int(input("Pilih nomor: ")) - 1
        print(f"Data {pendonor[pilih_nomor]['nama']} dihapus!\n")
        del pendonor[pilih_nomor]
    except ValueError:
        print("Nomor tidak valid bray!\n")

#Menu Admin
def menu_admin():
    while True:
        print("=== MENU ADMIN ===")
        print("1. Tambah\n2. Lihat\n3. Update\n4. Hapus\n5. Logout")
        pilih = input("Pilih: ")
        if pilih == "1":
            tambah()
        elif pilih == "2":
            lihat()
        elif pilih == "3":
            update()
        elif pilih == "4":
            hapus()
        elif pilih == "5":
            break
        else:
            print("Pilihan salah eee!\n")

#Menu Pendonor 
def menu_pendonor():
    while True:
        print("=== MENU PENDONOR ===")
        print("1. Lihat Data\n2. Logout")
        pilih = input("Pilih: ")
        if pilih == "1":
            lihat()
        elif pilih == "2":
            break
        else:
            print("Pilihan salah eee!\n")

#login
def login():
    while True:
        print("=== LOGIN ===")
        print("1. Admin\n2. Pendonor\n3. Keluar")
        pilih = input("Pilih: ")
        if pilih == "1":
            pw = input("Password admin: ")
            if pw == "120507":
                menu_admin()
            else:
                print("NEH SALAHHH!\n")
        elif pilih == "2":
            menu_pendonor()
        elif pilih == "3":
            break
        else:
            print("Pilihan salah eeee\n")

login()
