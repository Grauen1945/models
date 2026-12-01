from person.pengguna import Pengguna
from person.mahasiswa import mahasiswa
from person.dosen import dosen
from models.matakuliah import mataKuliah


class tendik(Pengguna):
    def __init__(self, nama, nip, jeniskelamin, email, password, no_hp, fakultas):
        super().__init__(nama, nip, jeniskelamin, email, password, no_hp)
        self.nip = nip
        self.fakultas = fakultas

    def lihat_profil(self):
        print(f"Nama          : {self.nama}")
        print(f"NIP           : {self.nip}")
        print(f"Jenis Kelamin : {self.jeniskelamin}")
        print(f"Email         : {self.email}")
        print(f"No. HP        : {self.no_hp}")
        print(f"Fakultas      : {self.fakultas}")

    def verifikasi_ukt_manual(self, mhs):
        mhs.status_pembayaran_ukt = True
        mhs.status_pengajuan_ukt = False
        print(f"[+] Pembayaran UKT {mhs.nama} ({mhs.nim}) diverifikasi LUNAS oleh {self.nama}.")

    def tampilkan_menu(self, daftar_akun, daftar_matkul, daftar_khs):
        while True:
            daftar_mhs = [u for u in daftar_akun if isinstance(u, mahasiswa)]
            print("\n" + "=" * 48)
            print(f"MENU TENDIK | {self.nama} (NIP: {self.nip})")
            print("=" * 48)
            print("1. Lihat Profil")
            print("2. Lihat Daftar Mahasiswa & Status UKT")
            print("3. Verifikasi Pembayaran UKT Mahasiswa")
            print("4. Tambah Mata Kuliah Baru")
            print("5. Ubah Jadwal Mata Kuliah")
            print("6. Ganti Password")
            print("0. Logout / Kembali ke Portal")

            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                self.lihat_profil()
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "2":
                for i, m in enumerate(daftar_mhs, start=1):
                    print(f"  {i}. {m.nama} ({m.nim}) -> {m.status_ukt_teks()}")
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "3":
                for i, m in enumerate(daftar_mhs, start=1):
                    print(f"  {i}. {m.nama} ({m.nim}) [{m.status_ukt_teks()}]")
                try:
                    no = int(input("Pilih nomor mahasiswa (0 = Kembali): "))
                    if 1 <= no <= len(daftar_mhs):
                        target = daftar_mhs[no - 1]
                        if target.status_pembayaran_ukt:
                            print("[i] UKT sudah LUNAS.")
                        elif not target.status_pengajuan_ukt:
                            print("[-] Mahasiswa belum mengajukan pembayaran UKT.")
                        else:
                            self.verifikasi_ukt_manual(target)
                except ValueError:
                    print("[-] Input harus berupa angka.")
            elif pilihan == "4":
                nama_mk = input("Nama Mata Kuliah (0 = Kembali): ").strip()
                if nama_mk in {"0", "batal", "kembali"}:
                    continue
                kode_mk = input("Kode Mata Kuliah (0 = Kembali): ").strip()
                try:
                    sks = int(input("Jumlah SKS: "))
                except ValueError:
                    print("[-] SKS harus angka.")
                    continue
                jadwal = input("Jadwal Kuliah: ").strip()
                daftar_dsn = [u for u in daftar_akun if isinstance(u, dosen)]
                for i, d in enumerate(daftar_dsn, start=1):
                    print(f"  {i}. {d.nama} (NIP: {d.nip})")
                try:
                    no_d = int(input("Pilih nomor dosen pengampu: "))
                    if 1 <= no_d <= len(daftar_dsn):
                        daftar_matkul.append(mataKuliah(nama_mk, kode_mk, sks, jadwal, daftar_dsn[no_d - 1]))
                        print(f"[+] Mata kuliah '{nama_mk}' berhasil ditambahkan.")
                except ValueError:
                    print("[-] Input harus angka.")
            elif pilihan == "5":
                for i, mk in enumerate(daftar_matkul, start=1):
                    print(f"  {i}. {mk.info_matkul()}")
                try:
                    no = int(input("Pilih nomor mata kuliah (0 = Kembali): "))
                    if 1 <= no <= len(daftar_matkul):
                        jadwal_baru = input("Jadwal baru: ").strip()
                        daftar_matkul[no - 1].ubah_jadwal(jadwal_baru)
                except ValueError:
                    print("[-] Input harus angka.")
            elif pilihan == "6":
                pw = input("Password baru (min. 8 karakter, 0 = Kembali): ")
                if pw not in {"0", "batal", "kembali"}:
                    self.password = pw
            elif pilihan == "0":
                print("[i] Logout berhasil.")
                break
            else:
                print("[-] Pilihan tidak valid.")