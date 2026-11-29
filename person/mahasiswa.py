from person.pengguna import Pengguna
from models.krs import KRS

class mahasiswa(Pengguna):
    def __init__(self, nama: str, nim: str, jenis_kelamin: str, email: str, password: str, nomor_hp: str, fakultas: str, jurusan: str):
        super().__init__(nama, jenis_kelamin, email, password, nomor_hp, fakultas, jurusan)
        self.nim = nim
        self.status_pembayaran_ukt = False
        self.krs_saat_ini = None
        self.transkrip_nilai = []

    @property
    def status_pembayaran_ukt(self) -> bool:
        return self._status_pembayaran_ukt

    @status_pembayaran_ukt.setter
    def status_pembayaran_ukt(self, status: bool):
        if isinstance(status, bool):
            self._status_pembayaran_ukt = status
        else:
            print("[-] Gagal: Tipe data status UKT harus boolean!")

    def bayar_ukt(self):
        self.status_pembayaran_ukt = True
        print(f"[+] Mahasiswa {self.nama} telah membayar UKT. Sistem KRS dibuka.")

    def buat_krs_baru(self, tahun_ajar : str, semester : str):
        if not self.status_pembayaran_ukt:
            print("[-] Gagal: Anda belum membayar UKT semester ini!")
            return
        self.krs_saat_ini = KRS(tahun_ajar, semester)
        print(f"[+] KRS {semester} {tahun_ajar} berhasil dibuat.")

    def ambil_matkul(self, mk):
        if self.krs_saat_ini is not None:
            self.krs_saat_ini.tambah_matkul(mk)
        else:
            print("Gagal: Buat KRS terlebih dahulu!")

    def ajukan_krs(self):
        if self.krs_saat_ini:
            self.krs_saat_ini.ajukan_validasi()
        else:
            print("Tidak ada KRS yang bisa diajukan.")

    def ajukan_pembayaran_ukt(self):
        if self.status_pembayaran_ukt:
            print(f"[i] UKT {self.nama} sudah LUNAS.")
            return
        if self.status_pengajuan_ukt:
            print(f"[i] Pengajuan pembayaran UKT {self.nama} sudah dikirim dan menunggu verifikasi Tendik.")
            return
        self.status_pengajuan_ukt = True
        print(f"[+] Pengajuan pembayaran UKT berhasil dikirim. Menunggu verifikasi Tendik.")

    