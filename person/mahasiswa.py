from person.pengguna import Pengguna
from models.krs import KRS


class mahasiswa(Pengguna):
    def __init__(self, nama, nim, jeniskelamin, email, password, no_hp, fakultas, jurusan):
        super().__init__(nama, nim, jeniskelamin, email, password, no_hp)
        self.nim = nim
        self.fakultas = fakultas
        self.jurusan = jurusan
        self.status_pembayaran_ukt = False
        self.status_pengajuan_ukt = False
        self.krs_saat_ini = None

    def lihat_profil(self):
        print(f"Nama          : {self.nama}")
        print(f"NIM           : {self.nim}")
        print(f"Jenis Kelamin : {self.jeniskelamin}")
        print(f"Email         : {self.email}")
        print(f"No. HP        : {self.no_hp}")
        print(f"Fakultas      : {self.fakultas} ({self.jurusan})")

    def status_ukt_teks(self) -> str:
        if self.status_pembayaran_ukt:
            return "LUNAS"
        if self.status_pengajuan_ukt:
            return "MENUNGGU VERIFIKASI TENDIK"
        return "BELUM BAYAR / BELUM DIAJUKAN"

    def buat_krs_baru(self, tahun_ajar, semester):
        if not self.status_pembayaran_ukt:
            print("[-] Gagal membuat KRS: UKT belum LUNAS.")
            return
        self.krs_saat_ini = KRS(self, tahun_ajar, semester)
        print(f"[+] KRS {semester} {tahun_ajar} berhasil dibuat.")

    def ambil_matkul(self, matkul):
        if self.krs_saat_ini is None:
            print("[-] Buat KRS terlebih dahulu.")
            return
        self.krs_saat_ini.tambah_matkul(matkul)

    def ajukan_krs(self):
        if self.krs_saat_ini is None:
            print("[-] Belum ada KRS.")
            return
        self.krs_saat_ini.ajukan()

    def _submenu_kelola_krs(self, daftar_matkul):
        if self.krs_saat_ini is None:
            print("[-] Anda belum membuat KRS. Pilih 'Buat KRS Baru' terlebih dahulu.")
            input("\nTekan Enter untuk kembali...")
            return

        krs = self.krs_saat_ini
        while True:
            print("\n" + "-" * 48)
            print(f"KELOLA & AJUKAN KRS ({krs.semester} {krs.tahunAjar})")
            print("-" * 48)
            krs.cetak()
            print("1. Tambah Mata Kuliah ke KRS")
            print("2. Hapus Mata Kuliah dari KRS")
            print("3. Ajukan KRS ke Dosen Wali")
            print("0. Kembali ke Menu Mahasiswa")

            aksi = input("Pilih aksi: ").strip()
            if aksi in {"0", "batal", "kembali"}:
                break

            elif aksi == "1":
                if krs.status_pengajuan or krs.status_validasi:
                    print("[-] KRS sudah diajukan/divalidasi, tidak bisa diubah.")
                    continue
                print("\nDaftar Mata Kuliah Tersedia (0 = Kembali):")
                for i, mk in enumerate(daftar_matkul, start=1):
                    print(f"  {i}. {mk.info_matkul()}")
                try:
                    no = int(input("Pilih nomor mata kuliah: "))
                    if no == 0:
                        continue
                    if 1 <= no <= len(daftar_matkul):
                        self.ambil_matkul(daftar_matkul[no - 1])
                    else:
                        print("[-] Nomor tidak valid.")
                except ValueError:
                    print("[-] Input harus berupa angka.")

            elif aksi == "2":
                if krs.status_pengajuan or krs.status_validasi:
                    print("[-] KRS sudah diajukan/divalidasi, tidak bisa diubah.")
                    continue
                if not krs.daftar_matkul:
                    print("[-] KRS masih kosong.")
                    continue
                for i, mk in enumerate(krs.daftar_matkul, start=1):
                    print(f"  {i}. {mk.info_matkul()}")
                kode = input("Kode MK yang dihapus (0 = Kembali): ").strip()
                if kode not in {"0", "batal", "kembali"}:
                    krs.hapus_matkul(kode)

            elif aksi == "3":
                if krs.status_validasi:
                    print("[i] KRS sudah disetujui dosen wali.")
                elif krs.status_pengajuan:
                    print("[i] KRS sudah diajukan, menunggu validasi.")
                else:
                    konf = input("Ajukan KRS sekarang? (y = Ya, 0 = Kembali): ").strip().lower()
                    if konf == "y":
                        self.ajukan_krs()
            else:
                print("[-] Pilihan tidak valid.")

    def tampilkan_menu(self, daftar_akun, daftar_matkul, daftar_khs):
        while True:
            print("\n" + "=" * 48)
            print(f"MENU MAHASISWA | {self.nama} ({self.nim})")
            print("=" * 48)
            print("1. Lihat Profil")
            print("2. Cek Status Pembayaran UKT")
            print("3. Ajukan Pembayaran UKT")
            print("4. Buat KRS Baru")
            print("5. Ajukan KRS (Tambah / Hapus / Ajukan ke Dosen)")
            print("6. Lihat KRS Saat Ini")
            print("7. Lihat KHS & IP Semester")
            print("8. Ganti Password")
            print("0. Logout / Kembali ke Portal")

            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                self.lihat_profil()
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "2":
                print(f"[i] Status UKT: {self.status_ukt_teks()}")
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "3":
                if self.status_pembayaran_ukt:
                    print("[i] UKT sudah LUNAS.")
                elif self.status_pengajuan_ukt:
                    print("[i] Pengajuan UKT sedang menunggu verifikasi Tendik.")
                else:
                    konf = input("Ajukan pembayaran UKT sekarang? (y = Ya, 0 = Kembali): ").strip().lower()
                    if konf == "y":
                        self.status_pengajuan_ukt = True
                        print(f"[+] Pengajuan UKT {self.nama} terkirim.")
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "4":
                tahun = input("Tahun Ajar (contoh 2025/2026, 0 = Kembali): ").strip()
                if tahun in {"0", "batal", "kembali"}:
                    continue
                semester = input("Semester (Ganjil/Genap, 0 = Kembali)      : ").strip()
                if semester in {"0", "batal", "kembali"}:
                    continue
                self.buat_krs_baru(tahun, semester)
                if self.krs_saat_ini is not None:
                    self._submenu_kelola_krs(daftar_matkul)
                else:
                    input("\nTekan Enter untuk kembali...")
            elif pilihan == "5":
                self._submenu_kelola_krs(daftar_matkul)
            elif pilihan == "6":
                if self.krs_saat_ini:
                    self.krs_saat_ini.cetak()
                else:
                    print("[-] Belum ada KRS.")
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "7":
                khs = daftar_khs.get(self.nim)
                if khs:
                    khs.cetak_khs()
                else:
                    print("[-] KHS belum tersedia.")
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "8":
                pw = input("Password baru (min. 8 karakter, 0 = Kembali): ")
                if pw not in {"0", "batal", "kembali"}:
                    self.password = pw
            elif pilihan == "0":
                print("[i] Logout berhasil.")
                break
            else:
                print("[-] Pilihan tidak valid.")