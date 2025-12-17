from abc import ABC, abstractmethod
from typing import List, Optional

# ============================================================
# 1. CLASS USER (ABSTRACT CLASS)
# ============================================================

class User(ABC):

    def __init__(self, nama: str, role: str):
        self.nama = nama
        self.role = role

    @abstractmethod
    def get_info(self) -> str:
        pass


# ============================================================
# 2. CLASS PASIEN
# ============================================================

class Pasien(User):

    def __init__(self, nama: str, jenis_kelamin: str, umur: int):
        super().__init__(nama, "pasien")
        self.jenis_kelamin = jenis_kelamin
        self.umur = umur
        self.nomor_antrian: Optional[int] = None

    def ambil_nomor_antrian(self, nomor: int) -> None:
        self.nomor_antrian = nomor

    def get_info(self) -> str:
        return f"[Pasien] {self.nama} | Jenis Kelamin: {self.jenis_kelamin} | Umur: {self.umur} | No: {self.nomor_antrian}"


# ============================================================
# 3. CLASS PETUGAS
# ============================================================

class Petugas(User):

    def __init__(self, nama: str):
        super().__init__(nama, "petugas")

    def panggil_antrian(self, antrian: 'Antrian') -> Optional['DetailAntrian']:
        return antrian.panggil_berikutnya()

    def ubah_status_antrian(self, item_antrian: Optional['DetailAntrian'], status: str) -> bool:
        if item_antrian:
            item_antrian.ubah_status(status)
            return True
        return False

    def get_info(self) -> str:
        return f"[Petugas] {self.nama} | Role: {self.role}"


# ============================================================
# 4. CLASS DETAILANTRIAN
# ============================================================

class DetailAntrian:

    def __init__(self, pasien: Pasien):
        self.pasien = pasien
        self.status = "menunggu"

    def ubah_status(self, status_baru: str) -> None:
        self.status = status_baru

    def get_status(self) -> str:
        return self.status

    def __str__(self) -> str:
        return f"{self.pasien.nama} - No {self.pasien.nomor_antrian} - Status: {self.status}"


# ============================================================
# 5. CLASS ANTRIAN
# ============================================================

class Antrian:

    def __init__(self):
        self.daftar_antrian: List[DetailAntrian] = []
        self.nomor_terakhir = 0

    def tambah_antrian(self, pasien: Pasien) -> DetailAntrian:
        self.nomor_terakhir += 1
        pasien.ambil_nomor_antrian(self.nomor_terakhir)
        item = DetailAntrian(pasien)
        self.daftar_antrian.append(item)
        return item

    def panggil_berikutnya(self) -> Optional[DetailAntrian]:
        for item in self.daftar_antrian:
            if item.status == "menunggu":
                item.ubah_status("dipanggil")  # Ubah status ke "dipanggil"
                return item
        return None

    def lihat_antrian(self) -> List[DetailAntrian]:
        return self.daftar_antrian

    def ringkasan_antrian(self) -> str:
        total = len(self.daftar_antrian)
        menunggu = sum(1 for item in self.daftar_antrian if item.status == "menunggu")
        dipanggil = sum(1 for item in self.daftar_antrian if item.status == "dipanggil")
        selesai = sum(1 for item in self.daftar_antrian if item.status == "selesai")
        return f"Total Antrian: {total} | Menunggu: {menunggu} | Dipanggil: {dipanggil} | Selesai: {selesai}"


# ============================================================
# 6. CLASS VALIDASIINPUT
# ============================================================

class ValidasiInput:

    @staticmethod
    def validasi_nama(nama: str) -> bool:
        if not isinstance(nama, str):
            return False
        nama_bersih = nama.strip()
        return nama_bersih != "" and all(ch.isalpha() or ch.isspace() for ch in nama_bersih)

    @staticmethod
    def validasi_umur(umur) -> bool:
        return isinstance(umur, int) and umur > 0

    @staticmethod
    def validasi_jenis_kelamin(jk: str) -> bool:
        return jk in ["L", "P"]


# ============================================================
# FUNGSI PENDUKUNG UNTUK PENGUJIAN (OPSIONAL)
# ============================================================

def daftar_pasien_baru(nama: str, jk: str, umur, validasi: ValidasiInput, antrian: Antrian) -> Optional[DetailAntrian]:

    errors = []
    if not validasi.validasi_nama(nama):
        errors.append("nama tidak valid")
    if not validasi.validasi_jenis_kelamin(jk):
        errors.append("jenis kelamin tidak valid")
    if not validasi.validasi_umur(umur):
        errors.append("umur tidak valid")
    
    if errors:
        print(f"  - Pengguna gagal mendaftar dikarenakan {', '.join(errors)}.")
        return None
    else:
        pasien = Pasien(nama, jk, umur)
        item = antrian.tambah_antrian(pasien)
        print(f"  - Data pasien '{nama}' berhasil terdaftar.")
        return item


# ============================================================
# BAGIAN UTAMA UNTUK MENJALANKAN KODE
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("      SISTEM ANTRIAN KLINIK PRATAMA TANJUNG LUMUT JAMBI")
    print("=" * 60)
    print()
    

    validasi = ValidasiInput()
    antrian = Antrian()
    petugas = Petugas("Dr. Pariyadi")
    

    print("1. PENDAFTARAN PASIEN")
    print("-" * 30)
    item1 = daftar_pasien_baru("Marsello", "L", 30, validasi, antrian)
    item2 = daftar_pasien_baru("Hasya", "P", 25, validasi, antrian)
    item3 = daftar_pasien_baru("", "L", 30, validasi, antrian)  # Gagal: nama kosong
    item4 = daftar_pasien_baru("dilla", "X", 40, validasi, antrian)  # Gagal: JK salah
    item5 = daftar_pasien_baru("Budi", "L", "abc", validasi, antrian)  # Gagal: umur non-angka
    item6 = daftar_pasien_baru("Friska", "", 25, validasi, antrian)  # Gagal: JK kosong
    item7 = daftar_pasien_baru("Budi123", "L", 30, validasi, antrian)  # Gagal: nama berisi angka
    print()
    

    print("2. INFO PASIEN YANG BERHASIL TERDAFTAR")
    print("-" * 40)
    if item1:
        print(f"  - {item1.pasien.get_info()}")
    if item2:
        print(f"  - {item2.pasien.get_info()}")
    print()
    

    print("3. DAFTAR ANTRIAN SAAT INI")
    print("-" * 30)
    for i, item in enumerate(antrian.lihat_antrian(), start=1):
        print(f"  {i}. {item}")
    print()
    

    print("4. RINGKASAN ANTRIAN AWAL")
    print("-" * 30)
    print(f"  {antrian.ringkasan_antrian()}")
    print()
    

    print("5. PANGGIL PASIEN PERTAMA")
    print("-" * 30)
    dipanggil1 = petugas.panggil_antrian(antrian)
    if dipanggil1:
        print(f"  Pasien dipanggil: {dipanggil1}")
    else:
        print("  Tidak ada pasien menunggu.")
    print()
    

    print("6. UBAH STATUS PASIEN PERTAMA KE SELESAI")
    print("-" * 40)
    if dipanggil1:
        petugas.ubah_status_antrian(dipanggil1, "selesai")
        print(f"  Status diubah: {dipanggil1}")
    print()
    

    print("7. PANGGIL PASIEN KEDUA")
    print("-" * 30)
    dipanggil2 = petugas.panggil_antrian(antrian)
    if dipanggil2:
        print(f"  Pasien dipanggil: {dipanggil2}")
    else:
        print("  Tidak ada pasien menunggu.")
    print()
    

    print("8. RINGKASAN ANTRIAN AKHIR")
    print("-" * 30)
    print(f"  {antrian.ringkasan_antrian()}")
    print()
    

    print("9. INFO PETUGAS")
    print("-" * 20)
    print(f"  {petugas.get_info()}")
    print()
    print("=" * 50)
    print("          SELESAI")
    print("=" * 50)