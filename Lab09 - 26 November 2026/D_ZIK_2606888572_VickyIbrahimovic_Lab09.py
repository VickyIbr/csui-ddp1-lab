"""
Lab 09 DDP 1 - Pacil Kos Predictor (TEMPLATE)

Nama  : Vicky Ibrahimovic
NPM   : 2606888572
Kelas : D

Memprediksi harga sewa kos per bulan dengan model regresi linear sederhana
berdasarkan luas kamar dan jarak ke kampus.

Ganti setiap ____ dengan nama method yang tepat (slide More on Classes).
"""

import sys
import tkinter as tk


class KamarKos:
    """Data satu kamar kos."""

    def __init__(self, nama, luas, jarak):
        # Constructor berfungsi Menyimpan nama, luas, dan jarak 
        self.nama = nama
        self.luas = luas
        self.jarak = jarak

    def __str__(self):
        # Method str untuk menampilan saat objek di-print,
        return f"{self.nama} ({self.luas:g} m2, {self.jarak:g} km)"

    def __repr__(self):
        # Menammpilan saat objek dipanggil di shell atau dalam sebuah list
        return f"KamarKos('{self.nama}','{self.luas}','{self.jarak}')"


class Harga:
    """Nominal harga sewa dalam rupiah."""

    def __init__(self, nilai=0):
        # Menyimpan nilai
        self.nilai = nilai

    def __str__(self):
        # Menampilkan saat objek di-print,
        # format Rp[nilai] dengan pemisah ribuan koma
        # Contoh: Rp1,662,500
        return f"Rp{self.nilai:,}"

    def __repr__(self):
        # Menampilkan saat objek dipanggil di shell atau
        return f"Rp{self.nilai:,}"

    def __add__(self, param):
        # Method add dari kiri dan logika untuk membedakan type dalam penjumalah
        if type(param) == Harga:
            return Harga(self.nilai + param.nilai)
        else:
            return Harga(self.nilai + param)

    def __radd__(self, param):
        # Method add dari kanan dan logika untuk membedakan type dalam penjumalah
        if type(param) == Harga:
            return Harga(param.nilai +self.nilai )
        else:
            return Harga(param + self.nilai )

    def __eq__(self, param):
        # Membandingkan harga dengan parameter
        return self.nilai == param


class KosPredictor:

    def __init__(self):
        # Constructor Kos Predictor
        self.bias = 500000
        self.bobot_luas = 100000
        self.bobot_jarak = -75000
        self.harga_minimum = 500000

    def prediksi(self, kamar):
        # Raise Error jika type kamar bukan Kamar kos
        if type(kamar) != KamarKos:
            raise TypeError
        # Formula Prediktor harga lalu kemudian direturn    
        harga = self.bias + self.bobot_luas * kamar.luas + self.bobot_jarak * kamar.jarak
        if harga < self.harga_minimum:
            return Harga(int(round(self.harga_minimum)))
        else:
            return Harga(int(round(harga)))


class KosApp(tk.Frame):
    """GUI sederhana Pacil Kos Predictor (bonus)."""

    def __init__(self, master=None):
        super().__init__(master)
        self.pack()
        self.predictor = KosPredictor()
        self.create_widgets()

    def create_widgets(self):
        # Label dan entry Luas Kamar
        self.label = tk.Label(self, text="Luas Kamar (m2):")
        self.label.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        self.entryluas = tk.Entry(self)
        self.entryluas.grid(row=0, column=1, padx=5, pady=5)

        #Label dan entry Jarak ke kampus
        self.label2 = tk.Label(self, text="Jarak ke kampus (km):")
        self.label2.grid(row=1, column=0, padx=5, pady=5, sticky="w")
        
        self.entryjarak = tk.Entry(self)
        self.entryjarak.grid(row=1, column=1, padx=5, pady=5)

        # Button Prediksi
        self.button = tk.Button(self, text="Prediksi", command=self.btn_prediksi_clicked)
        self.button.grid(row=2, column=0, columnspan=2, pady=5)

        # Label Hasil
        self.lbl_hasil = tk.Label(self, text="")
        self.lbl_hasil.grid(row=3, column=0, columnspan=2, pady=5)

    def btn_prediksi_clicked(self):
        # Get Luas dan ubah type ke float
        luas = float(self.entryluas.get())
        jarak = float(self.entryjarak.get())
        # Prediksi Harga
        harga = self.predictor.prediksi(KamarKos("",luas,jarak))
        # Mengganti Teks
        self.lbl_hasil.config(text=f"Hasil: {harga}")


def main():
    """Program utama mode terminal."""
    predictor = KosPredictor()
    print("=== PACIL KOS PREDICTOR ===")
    jumlah = int(input("Jumlah kos: "))

    daftar_kamar = []
    for nomor in range(1, jumlah + 1):
        print()
        print(f"Kos ke-{nomor}")
        nama = input("Nama kos: ")
        luas = float(input("Luas kamar (m2): "))
        jarak = float(input("Jarak ke kampus (km): "))
        daftar_kamar.append(KamarKos(nama, luas, jarak))

    print()
    print("=== HASIL PREDIKSI ===")
    daftar_harga = []
    for kamar in daftar_kamar:
        harga = predictor.prediksi(kamar)
        daftar_harga.append(harga)
        if harga == predictor.harga_minimum:
            print(f"{kamar}: {harga} (harga minimum)")
        else:
            print(f"{kamar}: {harga}")

    print()
    print(f"Daftar harga: {daftar_harga}")
    print(f"Total sewa semua kos: {sum(daftar_harga)}")


def jalankan_gui():
    """Menjalankan versi GUI (bonus)."""
    app = KosApp()
    app.master.title("Pacil Kos Predictor")
    app.master.mainloop()


if __name__ == "__main__":
    # Cara menjalankan:
    #   python nama_file.py       -> versi terminal
    #   python nama_file.py gui   -> versi GUI (bonus)
    if len(sys.argv) > 1 and sys.argv[1] == "gui":
        jalankan_gui()
    else:
        main()
