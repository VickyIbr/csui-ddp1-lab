# Inisialisasi class Canvas
class Canvas:
    # Constructor Canvas untuk membentuk kanvas
    def __init__(self, lebar, tinggi):
        self.lebar = lebar
        self.tinggi = tinggi
        self.kanvas = []

        self.kanvas = [
            ['.' for _ in range(lebar)]
            for _ in range(tinggi)
        ]

    # Method untuk menampilkan kanvas
    def tampilkan(self):
        for baris in self.kanvas:
            print(''.join(baris))

    # Method untuk menggambar bangun datar
    def gambar_bangun(self,bangun):
        bangun.gambar(self)

    # Method untuk menggambar bingkai
    def tambah_bingkai(self,bingkai):
        bingkai.gambar(self)

# Inisialisasi Class Bangun Datar
class BangunDatar:
    def __init__(self,x,y, tinggi):
        self.x = x
        self.y = y
        self.tinggi = tinggi

# Inisialisasi class segitiga dengan pewarisan class Bangun Datar
class Segitiga(BangunDatar):
    # Constructor untuk membentuk objek dengan mengambil super/pewarisan class bangun datar
    def __init__(self,x,y, tinggi):
        super().__init__(x,y,tinggi)
        
    # Fungsi untuk menggambar dengan mengganti list 2 dimensi dengan karakter *
    def gambar(self,kanvas):
        for baris in range(self.tinggi):
            for kolom in range(baris+1):
                try:
                    kanvas.kanvas[baris+self.y][kolom+self.x] = "*" 
                except Exception:
                    pass

# Inisialisasi class Persegi Panjang dengan pewarisan class Bangun Datar
class PersegiPanjang(BangunDatar):
    # Constructor untuk membentuk objek dengan mengambil super/pewarisan class bangun datar dan juga assign lebar
    def __init__(self,x,y, tinggi,lebar):
        super().__init__(x,y,tinggi)
        self.lebar = lebar

    # Fungsi untuk menggambar dengan mengganti list 2 dimensi dengan karakter #
    def gambar(self,kanvas):
        for baris in range(self.tinggi):
            for kolom in range(self.lebar):
                try:
                    kanvas.kanvas[baris+self.y][kolom+self.x] = "#" 
                except Exception:
                    pass


class Bingkai:
    # Constructor untuk membentuk objek dengan mengambil variabel karakter
    def __init__(self,karakter):
        self.karakter = karakter
    
    # Fungsi untuk menggambar dengan mengganti list 2 dimensi dengan karakter sesuai atribut yang dipunya
    def gambar(self, kanvas):
        tinggi = len(kanvas.kanvas)
        lebar = len(kanvas.kanvas[0])

        for baris in range(tinggi):
            for kolom in range(lebar):
                if baris == 0 or baris == tinggi - 1 or kolom == 0 or kolom == lebar - 1:
                    kanvas.kanvas[baris][kolom] = self.karakter
                    
# Program Utama
def main():

    # Minta lebar dan tinggi kanvas, buat objek Canvas, lalu menampilkan kanvas awal.
    l_kanvas = int(input("Lebar kanvas: "))
    t_kanvas = int(input("Tinggi kanvas: "))
    kanvas = Canvas(l_kanvas,t_kanvas)
    kanvas.tampilkan()

    # Perulangan untuk meminta pilihan
    while True:
        # Print Pilihan
        print("""
        Menu:
        1. Gambar Segitiga
        2. Gambar Persegi Panjang
        3. Tampilan Kanvas
        4. Tambah Bingkai
        5. Keluar""")

        # meminta input pilihan
        pilihan = input("Pilih menu (1-5) : ")

        # Percabangan Pilihan
        match pilihan:
            case "1":
                # Minta x, y dan tinggi dan membentuk objek segitiga
                posisi_x = int(input("Masukkan posisi x: "))
                posisi_y = int(input("Masukkan posisi y: "))
                tinggi = int(input("Masukkan tinggi segitiga: "))
                bangun = Segitiga(posisi_x,posisi_y,tinggi)

                # Menggambar Bangun dan Menampilkan kanvas
                kanvas.gambar_bangun(bangun)
                kanvas.tampilkan()
            case "2":
                # Minta x, y dan tinggi, lebar dan membentuk objek persegi panjang
                posisi_x = int(input("Masukkan posisi x: "))
                posisi_y = int(input("Masukkan posisi y: "))
                tinggi = int(input("Masukkan tinggi persegi panjang: "))
                lebar = int(input("Masukkan lebar persegi panjang: "))
                bangun = PersegiPanjang(posisi_x,posisi_y,tinggi,lebar)

                # Menggambar Bangun dan Menampilkan kanvas
                kanvas.gambar_bangun(bangun)
                kanvas.tampilkan()
            case "3":
                # Memanggil Method tampilkan dari kanvas untuk menampilan kanvas
                kanvas.tampilkan()
            case "4":
                # Minta karakter dan membentuk bingkai
                karakter_bingkai  = input("Masukkan satu karakter bingkai: ")
                bingkai = Bingkai(karakter_bingkai)

                # Menggambar kanvas dan Menampilkan kanvas
                kanvas.tambah_bingkai(bingkai)
                kanvas.tampilkan()
            case "5":
                # Mencetak terima kasih dan melakukan pengentian perulangan
                print("Terima kasih telah menggunakan program ini.")
                break

if __name__ == "__main__":
    main()