
daftar_tugas =[]


    
def tambahTugas(tgs):
    daftar_tugas.append(tgs)
    print(f"{tgs} Berhasil ditambahkan!")
    
def LihatTugas():
    if not daftar_tugas:
        print("Tidak ada tugas")
    else:
        print("----------------------------")
        for nomor, tugas in enumerate(daftar_tugas, start=1):
            print(f"{nomor}. {tugas}")
        print("----------------------------")
            
def HapusTugas():
    if not daftar_tugas:
        print("Daftar kosong, tidak ada yang bisa dihapus")
    else:
        LihatTugas()
        try:
            nomor_pilihan = int(input("Masukan NO yang ingin dihapus: "))
            indeks = nomor_pilihan - 1
            if 0 <= indeks < len(daftar_tugas):
                tugas_terhapus = daftar_tugas.pop(indeks)
                print(f"{tugas_terhapus} Berhasil dihapus!") 
            else:
                print("Nomor tidak valid!")
        except ValueError:
            print("\n Error: Input harus berupa angka")
       
print("===== APLIKASI TO DO LIST TUGAS =====")
while True:
    
    print("1. Tambah Tugas")
    print("2. Lihat semua tugas")
    print("3. Hapus tugas")
    print("4. Keluar")
    
    InputPilihan = str(input("Masukan Menu: "))
    
    if InputPilihan == "1":
        InputTambahTugas = input("Masukan tugas: ")
        tambahTugas(InputTambahTugas)
                
    elif InputPilihan == "2":
        LihatTugas()
            
    elif InputPilihan == "3":
        HapusTugas()
                    
    elif InputPilihan == "4":
        print("Terimakasih")
        break
        
    else:
        print("Pilihan menu tidak valid!!")