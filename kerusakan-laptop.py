import tkinter as tk
from tkinter import messagebox

# DATA KERUSAKAN, GEJALA, DAN SOLUSI
# Struktur: "Nama Kerusakan": {"gejala": ["Gejala1", "Gejala2", ...], "solusi": "Solusi Singkat"}
database_kerusakan = {
    "RAM Rusak": {
        "gejala": ["beep_berulang", "tidak_tampil_layar"],
        "solusi": "Coba bersihkan pin RAM dengan penghapus pensil, lalu pasang kembali. Jika masih gagal, ganti RAM."
    },
    "Power Supply (PSU) Lemah": {
        "gejala": ["mati_mendadak", "kipas_tidak_mutar", "bau_hangus"],
        "solusi": "Segera cabut dari listrik. Periksa kabel power dan segera ganti PSU dengan daya yang memadai."
    },
    "Overheat (Prosesor)": {
        "gejala": ["mati_mendadak", "suhu_panas", "kipas_berisik"],
        "solusi": "Bersihkan debu pada kipas atau heatsink dan aplikasikan ulang thermal paste pada prosesor."
    },
    "VGA Bermasalah": {
        "gejala": ["layar_artifak", "tidak_tampil_layar"],
        "solusi": "Periksa pendingaran VGA, bersihkan pin konektor, perbarui driver layar, atau ganti VGA card."
    },
    "Hardisk Corrupt": {
        "gejala": ["suara_klik", "booting_lama"],
        "solusi": "Lakukan backup data secepatnya. Gunakan CHKDSK untuk perbaikan sementara atau segera ganti ke SSD."
    }
}

# DAFTAR SEMUA GEJALA UNTUK PERTANYAAN
semua_gejala = [
    ("beep_berulang", "Apakah terdengar bunyi beep panjang/berulang saat dinyalakan?"),
    ("tidak_tampil_layar", "Apakah tidak ada tampilan apapun di layar monitor (No Display)?"),
    ("mati_mendadak", "Apakah PC/Laptop sering mati mendadak saat digunakan?"),
    ("kipas_tidak_mutar", "Apakah kipas PSU atau prosesor tidak berputar sama sekali?"),
    ("bau_hangus", "Apakah tercium bau hangus dari dalam perangkat?"),
    ("suhu_panas", "Apakah suhu perangkat atau prosesor terasa sangat panas?"),
    ("kipas_berisik", "Apakah suara kipas terdengar sangat berisik/kasar?"),
    ("layar_artifak", "Apakah muncul garis-garis aneh atau artifak pada layar?"),
    ("suara_klik", "Apakah terdengar ketukan keras (klik) berulang dari arah hardisk?"),
    ("booting_lama", "Apakah proses booting awal masuk Windows terasa sangat lambat?")
]

class AplikasiPakarLaptop:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Kerusakan Komputer/Laptop")
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label judul / pertanyaan
        self.label_tanya = tk.Label(root, text="Sistem Pakar Diagnosa Kerusakan", font=("Arial", 12, "bold"))
        self.label_tanya.pack(pady=30)

        # Tombol mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya, width=20)
        self.btn_mulai.pack(pady=10)

        # Frame tombol jawaban (disembunyikan di awal)
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=12, command=lambda: self.jawab("y"))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=12, command=lambda: self.jawab("t"))
        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()  # Sembunyikan tombol mulai
        self.frame_jawaban.pack(pady=10)  # Tampilkan tombol jawaban
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=teks, font=("Arial", 11, "normal"))
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil_kerusakan = []
        # Mencari kecocokan gejala
        for kerusakan, info in database_kerusakan.items():
            syarat_gejala = info["gejala"]
            # cek apakah gejala_terpilih mengandung semua syarat penyakit
            if len(self.gejala_terpilih) > 0 and all(S in self.gejala_terpilih for S in syarat_gejala):
                hasil_kerusakan.append((kerusakan, info["solusi"]))

        # Menampilkan output
        if hasil_kerusakan:
            pesan = "=== HASIL DIAGNOSA ===\n\n"
            for nama, solusi in hasil_kerusakan:
                pesan += f"Kerusakan: {nama}\nSolusi: {solusi}\n\n"
        else:
            pesan = "=== HASIL DIAGNOSA ===\n\nGejala tidak cocok dengan penyakit/kerusakan umum yang ada di dalam database.\n\nSolusi: Kami sarankan membawa komputer/laptop Anda langsung ke teknisi atau tempat servis terdekat."

        messagebox.showinfo("Hasil Diagnosa", pesan)

        # Reset ke awal
        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.label_tanya.config(text="Diagnosa Selesai. Apakah Anda ingin mengulang?", font=("Arial", 11, "bold"))

# Menjalankan Aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("500x250")
    app = AplikasiPakarLaptop(root)
    root.mainloop()