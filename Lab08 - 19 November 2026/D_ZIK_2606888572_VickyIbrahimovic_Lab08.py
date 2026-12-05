class Lagu:
    """Representasi lagu pada aplikasi Pacil Music."""

    # Pembuatan Constructor Lagu
    def __init__(self, judul, penyanyi, genre):
        self.judul = judul
        self.penyanyi = penyanyi
        self.genre = genre
        self.__disukai = False
        self.__daftar_rating = []

    # Implementasi method __str__ untuk mengembalian identtitas lagu
    def __str__(self):
        return f"{self.judul} - {self.penyanyi} - ({self.genre})"

    # Implementasi method cocok_genre() untuk mencocokan genre
    def cocok_genre(self, genre):
        return self.genre.lower() == genre.lower() 

    # Implementasi method buat_link() Untuk membuat link
    def buat_link(self):
        return f"pacilmusic.id/{self.judul.lower().replace(" ","-")}-{self.penyanyi.lower()}"

    # Implementasi method toggle_like() untuk mengubah like
    def toggle_like(self):
        self.__disukai = not self.__disukai
        return self.__disukai

    # Implementasi method is_disukai() untuk mengembalikan nilai __disukai
    def is_disukai(self):
        return self.__disukai

    # Implementasi method beri_rating() untuk memberi rating
    def beri_rating(self, nilai):
        self.__daftar_rating.append(nilai)

    # Implementasi method rata_rating() untuk mengembalikan nilai rating
    def rata_rating(self):
        return float(sum(self.__daftar_rating)/len(self.__daftar_rating))


# ==================== PROGRAM UTAMA ====================
def main():
    # Print Header
    print("=== PACIL MUSIC ===")
    # Input Jumlah Lagu
    n = int(input("Masukkan jumlah lagu: "))

    # Inisiasi Daftar Lagu
    daftar_lagu = []
    # Perulangan untuk membuat objek lagu
    for i in range(1, n + 1):
        print(f"\nLagu ke-{i}")
        judul = input("Judul: ")
        penyanyi = input("Penyanyi: ")
        genre = input("Genre: ")
        daftar_lagu.append(Lagu(judul,penyanyi,genre))

    # Print Pilihan
    print("\n=== MENU PACIL MUSIC ===")
    print("1. Lihat daftar lagu")
    print("2. Cari lagu berdasarkan genre")
    print("3. Bagikan lagu")
    print("4. Like/unlike lagu")
    print("5. Lihat lagu yang disukai")
    print("6. Beri rating lagu")
    print("7. Lihat rata-rata rating lagu")
    print("8. Keluar")

    # Looping tanpa henti untuk memilih menu
    while True:
        # input pilih menu
        menu = input("\nPilih menu: ")

        # Percababangan menu 1 untuk lihat daftar lagu
        if menu == "1":
            for i,lagu in enumerate(daftar_lagu):
                print(f"{i+1}. {lagu.judul} - {lagu.penyanyi} ({lagu.genre})")

        # Percababangan menu 2 untuk Cari lagu berdasarkan genre
        elif menu == "2":
            genre_input = input("Genre: ")
            lagu_daf = []
            for i,lagu in enumerate(daftar_lagu):
                if lagu.cocok_genre(genre_input):
                    lagu_daf.append(str(i+1))
            print(f"Nomor lagu dengan genre pop: {", ".join(lagu_daf)}")

        # Percababangan menu 3 untuk Bagikan lagu 
        elif menu == "3":
            nomor_input = int(input("Nomor lagu: "))
            print(f"Link: {daftar_lagu[nomor_input-1].buat_link()}")

        # Percababangan menu 4 untuk Like/unlike lagu
        elif menu == "4":
            nomor_input = int(input("Nomor lagu: "))
            daftar_lagu[nomor_input-1].toggle_like()
            print(f"Lagu nomor {nomor_input} ditambahkan ke Lagu yang Disukai")

        # Percababangan menu 5 untuk Lihat lagu yang disukai
        elif menu == "5":
            lagu_daf = []
            for i,lagu in enumerate(daftar_lagu):
                if lagu.is_disukai():
                    lagu_daf.append(str(i+1))
            if lagu_daf:
                print(f"Nomor lagu yang disukai: {", ".join(lagu_daf)}")
            else:
                print("Belum ada lagu yang disukai.")

        # Percababangan menu 6 untuk Beri rating lagu
        elif menu == "6":
            nomor_input = int(input("Nomor lagu: "))
            rating_input = int(input("Rating (1-5): "))

            daftar_lagu[nomor_input-1].beri_rating(rating_input)
            print(f"Rating {rating_input} untuk lagu nomor {nomor_input} berhasil dicatat")

        # Percababangan menu 7 untuk Lihat rata-rata rating lagu
        elif menu == "7":
            nomor_input = int(input("Nomor lagu: "))
            print(f"Rata-rata rating lagu nomor 1: {daftar_lagu[nomor_input-1].rata_rating()}")

        # Percababangan menu 8 untuk keluar
        elif menu == "8":
            print("Terima kasih telah menggunakan Pacil Music!")
            break


if __name__ == "__main__":
    main()



