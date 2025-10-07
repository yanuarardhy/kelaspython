# Parent class untuk file handler
class FileHandler:
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                return f.read()
        except FileNotFoundError:
            return "File tidak ditemukan."


# Child class untuk menulis data obat
class ObatWriter(FileHandler):
    def write(self, data_obat):
        with open(self.filename, "a", encoding="utf-8") as f:
            f.write(data_obat + "\n")
        return "Data obat berhasil ditambahkan."


# Child class untuk mengedit data obat
class ObatEditor(FileHandler):
    def replace(self, nama_obat_lama, nama_obat_baru):
        try:
            with open(self.filename, "r+", encoding="utf-8") as f:
                data = f.readlines()
                f.seek(0)
                found = False
                for line in data:
                    if nama_obat_lama in line:
                        line = line.replace(nama_obat_lama, nama_obat_baru)
                        found = True
                    f.write(line)
                f.truncate()
            return "Data obat berhasil diubah." if found else "Obat tidak ditemukan."
        except FileNotFoundError:
            return "File tidak ditemukan."

    def delete(self, nama_obat):
        try:
            with open(self.filename, "r+", encoding="utf-8") as f:
                data = f.readlines()
                f.seek(0)
                new_data = [line for line in data if nama_obat not in line]
                f.writelines(new_data)
                f.truncate()
            return "Data obat berhasil dihapus."
        except FileNotFoundError:
            return "File tidak ditemukan."


# Main program (CLI)
if __name__ == "__main__":
    filename = "data_obat.txt"

    while True:
        print("\n=== APLIKASI MANAJEMEN DATA OBAT ===")
        print("1. Tambah Data Obat")
        print("2. Lihat Data Obat")
        print("3. Edit Nama Obat")
        print("4. Hapus Obat")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            nama = input("Masukkan nama obat: ")
            dosis = input("Masukkan dosis obat: ")
            stok = input("Masukkan jumlah stok: ")
            data = f"Nama: {nama}, Dosis: {dosis}, Stok: {stok}"
            writer = ObatWriter(filename)
            print(writer.write(data))

        elif pilihan == "2":
            reader = FileHandler(filename)
            print("\n=== DATA OBAT ===")
            print(reader.read())

        elif pilihan == "3":
            lama = input("Masukkan nama obat yang ingin diganti: ")
            baru = input("Masukkan nama obat baru: ")
            editor = ObatEditor(filename)
            print(editor.replace(lama, baru))

        elif pilihan == "4":
            hapus = input("Masukkan nama obat yang ingin dihapus: ")
            editor = ObatEditor(filename)
            print(editor.delete(hapus))

        elif pilihan == "5":
            print("Keluar dari aplikasi...")
            break

        else:
            print("Pilihan tidak valid.")
