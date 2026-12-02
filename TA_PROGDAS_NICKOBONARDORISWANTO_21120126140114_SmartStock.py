import tkinter as tk
from tkinter import messagebox

# =====================================================================
# MODUL 6: OOP II (Encapsulation, Getter & Setter)
# Membungkus data barang dengan atribut private (__nama, __stok, __harga)
# =====================================================================
class Barang:
    def __init__(self, nama, stok, harga):
        self.__nama = nama      # Atribut private
        self.__stok = stok      # Atribut private
        self.__harga = harga    # Atribut private

    # Getter untuk mengambil data
    def get_nama(self):
        return self.__nama

    def get_stok(self):
        return self.__stok

    def get_harga(self):
        return self.__harga

    # Setter untuk mengubah nilai stok secara aman
    def set_stok(self, stok_baru):
        self.__stok = stok_baru


# =====================================================================
# MODUL 1: Variabel, Tipe Data, dan Array (List)
# Menyimpan kumpulan objek Barang di dalam List
# =====================================================================
daftar_barang = [
    Barang("Indomie Goreng", 20, 3500),
    Barang("Indomie Soto", 20, 3500),
    Barang("Kopi Kapal Api", 15, 2000),
    Barang("Air Mineral 600ml", 30, 4000),
    Barang ("Ayam 1 KG", 5, 50000),
    Barang ("Dunhill Blue Light", 10, 36000)

]


# =====================================================================
# MODUL 4: Function & Method
# Fungsi terpisah untuk memperbarui tampilan, menambah stok, & transaksi
# =====================================================================
def perbarui_tampilan_stok():
    # Mengosongkan area teks sebelum diisi ulang
    text_stok.config(state=tk.NORMAL)
    text_stok.delete("1.0", tk.END)
    
    # MODUL 3: Perulangan (for loop)
    # Menampilkan seluruh barang dan sisa stok dari list ke layar
    header = f"{'No':<4} {'Nama Barang':<22} {'Harga':<10} {'Sisa Stok'}\n"
    text_stok.insert(tk.END, header)
    text_stok.insert(tk.END, "-" * 50 + "\n")
    
    for index, item in enumerate(daftar_barang, start=1):
        baris = f"{index:<4} {item.get_nama():<22} Rp{item.get_harga():<8} {item.get_stok()} pcs\n"
        text_stok.insert(tk.END, baris)
        
    text_stok.config(state=tk.DISABLED)


def tambah_barang_gudang():
    nama_input = entry_nama_gudang.get().strip()
    stok_input = entry_stok_gudang.get().strip()
    harga_input = entry_harga_gudang.get().strip()

    # MODUL 2: Pengkondisian (if - else) untuk validasi input
    if not nama_input or not stok_input.isdigit() or not harga_input.isdigit():
        messagebox.showerror("Input Error", "Pastikan nama terisi serta stok & harga berupa angka!")
        return

    jumlah_tambah = int(stok_input)
    harga_baru = int(harga_input)

    # MODUL 3: Perulangan untuk mengecek apakah barang sudah ada di gudang
    barang_ditemukan = False
    for item in daftar_barang:
        if item.get_nama().lower() == nama_input.lower():
            # Jika sudah ada, tambahkan stoknya via Setter (Modul 6)
            stok_sekarang = item.get_stok()
            item.set_stok(stok_sekarang + jumlah_tambah)
            barang_ditemukan = True
            messagebox.showinfo("Info Gudang", f"Stok '{item.get_nama()}' berhasil ditambah +{jumlah_tambah}!")
            break

    # Jika barang belum ada, buat objek baru dan masukkan ke List (Modul 1 & 6)
    if not barang_ditemukan:
        barang_baru = Barang(nama_input, jumlah_tambah, harga_baru)
        daftar_barang.append(barang_baru)
        messagebox.showinfo("Info Gudang", f"Barang baru '{nama_input}' berhasil ditambahkan!")

    # Bersihkan kolom input & refresh daftar stok
    entry_nama_gudang.delete(0, tk.END)
    entry_stok_gudang.delete(0, tk.END)
    entry_harga_gudang.delete(0, tk.END)
    perbarui_tampilan_stok()


def proses_transaksi_kasir():
    nama_beli = entry_nama_kasir.get().strip()
    jumlah_beli_str = entry_jumlah_kasir.get().strip()

    # MODUL 2: Pengkondisian validasi input kasir
    if not nama_beli or not jumlah_beli_str.isdigit():
        messagebox.showerror("Input Error", "Masukkan nama barang dan jumlah beli dengan benar!")
        return

    jumlah_beli = int(jumlah_beli_str)
    if jumlah_beli <= 0:
        messagebox.showwarning("Peringatan", "Jumlah beli minimal 1!")
        return

    # MODUL 3: Perulangan mencari barang yang dibeli di dalam gudang
    for item in daftar_barang:
        if item.get_nama().lower() == nama_beli.lower():
            stok_tersedia = item.get_stok()
            
            # MODUL 2: Pengkondisian pengecekan ketersediaan stok gudang
            if jumlah_beli <= stok_tersedia:
                # Kurangi stok menggunakan Setter (Modul 6)
                sisa_stok = stok_tersedia - jumlah_beli
                item.set_stok(sisa_stok)
                
                total_bayar = jumlah_beli * item.get_harga()
                label_total.config(text=f"Total Bayar: Rp {total_bayar:,}")
                messagebox.showinfo(
                    "Transaksi Berhasil",
                    f"Pembelian {jumlah_beli}x {item.get_nama()} berhasil!\n"
                    f"Total: Rp {total_bayar:,}\n"
                    f"Sisa stok di gudang: {sisa_stok} pcs"
                )
                
                # Bersihkan input & perbarui layar stok
                entry_nama_kasir.delete(0, tk.END)
                entry_jumlah_kasir.delete(0, tk.END)
                perbarui_tampilan_stok()
            else:
                # Peringatan jika stok tidak mencukupi
                messagebox.showwarning(
                    "Stok Tidak Cukup!",
                    f"Stok '{item.get_nama()}' hanya tersisa {stok_tersedia} pcs.\n"
                    f"Transaksi dibatalkan."
                )
            return

    # Jika loop selesai dan barang tidak ditemukan
    messagebox.showerror("Tidak Ditemukan", f"Barang '{nama_beli}' tidak terdaftar di gudang!")


# =====================================================================
# MODUL VIII: GUI Programming (Tkinter)
# Menyusun tampilan antarmuka pengguna (Window, Frame, Label, Entry, Button)
# =====================================================================
root = tk.Tk()
root.title("Sistem Pengecekan Stok Gudang & Kasir")
root.geometry("540x620")
root.resizable(False, False)

# Judul Utama
judul = tk.Label(root, text="SmartStock", font=("Arial", 14, "bold"), pady=10)
judul.pack()

# --- FRAME 1: INPUT STOK GUDANG ---
frame_gudang = tk.LabelFrame(root, text=" 1. Input / Tambah Stok Gudang ", font=("Arial", 10, "bold"), padx=10, pady=10)
frame_gudang.pack(fill="x", padx=15, pady=5)

tk.Label(frame_gudang, text="Nama Barang:").grid(row=0, column=0, sticky="w", pady=3)
entry_nama_gudang = tk.Entry(frame_gudang, width=30)
entry_nama_gudang.grid(row=0, column=1, padx=5, pady=3)

tk.Label(frame_gudang, text="Jumlah Stok:").grid(row=1, column=0, sticky="w", pady=3)
entry_stok_gudang = tk.Entry(frame_gudang, width=30)
entry_stok_gudang.grid(row=1, column=1, padx=5, pady=3)

tk.Label(frame_gudang, text="Harga Satuan (Rp):").grid(row=2, column=0, sticky="w", pady=3)
entry_harga_gudang = tk.Entry(frame_gudang, width=30)
entry_harga_gudang.grid(row=2, column=1, padx=5, pady=3)

btn_tambah = tk.Button(frame_gudang, text="Simpan / Tambah Stok", bg="#4CAF50", fg="white", font=("Arial", 9, "bold"), command=tambah_barang_gudang)
btn_tambah.grid(row=3, column=1, sticky="e", pady=8)

# --- FRAME 2: TRANSAKSI KASIR ---
frame_kasir = tk.LabelFrame(root, text=" 2. Transaksi Kasir (Pengurangan Stok) ", font=("Arial", 10, "bold"), padx=10, pady=10)
frame_kasir.pack(fill="x", padx=15, pady=5)

tk.Label(frame_kasir, text="Nama Barang Dibeli:").grid(row=0, column=0, sticky="w", pady=3)
entry_nama_kasir = tk.Entry(frame_kasir, width=30)
entry_nama_kasir.grid(row=0, column=1, padx=5, pady=3)

tk.Label(frame_kasir, text="Jumlah Beli:").grid(row=1, column=0, sticky="w", pady=3)
entry_jumlah_kasir = tk.Entry(frame_kasir, width=30)
entry_jumlah_kasir.grid(row=1, column=1, padx=5, pady=3)

label_total = tk.Label(frame_kasir, text="Total Bayar: Rp 0", font=("Arial", 10, "bold"), fg="#1E88E5")
label_total.grid(row=2, column=0, sticky="w", pady=5)

btn_beli = tk.Button(frame_kasir, text="Proses Pembelian", bg="#2196F3", fg="white", font=("Arial", 9, "bold"), command=proses_transaksi_kasir)
btn_beli.grid(row=2, column=1, sticky="e", pady=5)

# --- FRAME 3: MONITORING DAFTAR STOK GUDANG ---
frame_monitor = tk.LabelFrame(root, text=" 3. Daftar Stok Gudang Real-Time ", font=("Arial", 10, "bold"), padx=10, pady=10)
frame_monitor.pack(fill="both", expand=True, padx=15, pady=5)

text_stok = tk.Text(frame_monitor, height=10, font=("Consolas", 10), bg="#F9F9F9")
text_stok.pack(fill="both", expand=True)

# Tampilkan data stok awal saat aplikasi pertama kali dibuka
perbarui_tampilan_stok()

# Jalankan loop utama GUI
root.mainloop()