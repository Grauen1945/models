from person.pengguna import Pengguna
from person.mahasiswa import mahasiswa
from models.hasilstudi import hasilStudi


class dosen(Pengguna):
    def __init__(self, nama, nip, jeniskelamin, email, password, no_hp, fakultas, jurusan):
        super().__init__(nama, nip, jeniskelamin, email, password, no_hp)
        self.nip = nip
        self.fakultas = fakultas
        self.jurusan = jurusan
        self.anak_wali = []

    def lihat_profil(self):
        print(f"Nama          : {self.nama}")
        print(f"NIP           : {self.nip}")
        print(f"Jenis Kelamin : {self.jeniskelamin}")
        print(f"Email         : {self.email}")
        print(f"No. HP        : {self.no_hp}")
        print(f"Fakultas      : {self.fakultas} ({self.jurusan})")

    def tambah_anak_wali(self, mhs):
        if mhs not in self.anak_wali:
            self.anak_wali.append(mhs)

    def validasi_krs_mahasiswa(self, mhs):
        if mhs.krs_saat_ini is None:
            print(f"[-] Mahasiswa {mhs.nama} belum membuat KRS.")
            return
        if not mhs.krs_saat_ini.status_pengajuan:
            print(f"[-] KRS {mhs.nama} belum diajukan.")
            return
        mhs.krs_saat_ini.status_validasi = True
        print(f"[+] KRS {mhs.nama} berhasil divalidasi oleh {self.nama}.")

    def input_nilai(self, mhs, khs, matkul, nilai_huruf):
        khs.tambah_nilai(matkul, nilai_huruf)
        print(f"[+] Nilai {nilai_huruf} untuk MK {matkul.nama_mk} berhasil diinput ke KHS {mhs.nama}.")

    def tampilkan_menu(self, daftar_akun, daftar_matkul, daftar_khs):
        while True:
            daftar_mhs = [u for u in daftar_akun if isinstance(u, mahasiswa)]
            print("\n" + "=" * 48)
            print(f"MENU DOSEN | {self.nama} (NIP: {self.nip})")
            print("=" * 48)
            print("1. Lihat Profil")
            print("2. Lihat Daftar Mahasiswa & Status KRS")
            print("3. Validasi (ACC) KRS Mahasiswa")
            print("4. Input Nilai Mahasiswa ke KHS")
            print("5. Ganti Password")
            print("0. Logout / Kembali ke Portal")

            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                self.lihat_profil()
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "2":
                for i, m in enumerate(daftar_mhs, start=1):
                    if m.krs_saat_ini is None:
                        st = "Belum buat KRS"
                    elif m.krs_saat_ini.status_validasi:
                        st = "Disetujui"
                    elif m.krs_saat_ini.status_pengajuan:
                        st = "Menunggu Validasi"
                    else:
                        st = "Draft"
                    print(f"  {i}. {m.nama} ({m.nim}) | KRS: {st}")
                input("\nTekan Enter untuk kembali...")
            elif pilihan == "3":
                for i, m in enumerate(daftar_mhs, start=1):
                    print(f"  {i}. {m.nama} ({m.nim})")
                try:
                    no = int(input("Pilih nomor mahasiswa (0 = Kembali): "))
                    if 1 <= no <= len(daftar_mhs):
                        self.validasi_krs_mahasiswa(daftar_mhs[no - 1])
                except ValueError:
                    print("[-] Input harus berupa angka.")
            elif pilihan == "4":
                for i, m in enumerate(daftar_mhs, start=1):
                    print(f"  {i}. {m.nama} ({m.nim})")
                try:
                    no_mhs = int(input("Pilih nomor mahasiswa (0 = Kembali): "))
                    if not (1 <= no_mhs <= len(daftar_mhs)):
                        continue
                    target = daftar_mhs[no_mhs - 1]
                    if target.krs_saat_ini is None or not target.krs_saat_ini.status_validasi:
                        print("[-] KRS mahasiswa belum dibuat atau belum disetujui.")
                        continue
                    list_mk = target.krs_saat_ini.daftar_matkul
                    for j, mk in enumerate(list_mk, start=1):
                        print(f"  {j}. {mk.info_matkul()}")
                    no_mk = int(input("Pilih nomor mata kuliah (0 = Kembali): "))
                    if not (1 <= no_mk <= len(list_mk)):
                        continue
                    huruf = input("Nilai huruf (A/B/C/D/E): ").strip().upper()
                    if huruf not in {"A", "B", "C", "D", "E"}:
                        print("[-] Nilai huruf tidak valid.")
                        continue
                    if target.nim not in daftar_khs:
                        daftar_khs[target.nim] = hasilStudi(
                            target, target.krs_saat_ini.tahunAjar, target.krs_saat_ini.semester
                        )
                    self.input_nilai(target, daftar_khs[target.nim], list_mk[no_mk - 1], huruf)
                except ValueError:
                    print("[-] Input harus berupa angka.")
            elif pilihan == "5":
                pw = input("Password baru (min. 8 karakter, 0 = Kembali): ")
                if pw not in {"0", "batal", "kembali"}:
                    self.password = pw
            elif pilihan == "0":
                print("[i] Logout berhasil.")
                break
            else:
                print("[-] Pilihan tidak valid.")