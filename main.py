from person.dosen import dosen
from person.tendik import tendik
from person.mahasiswa import mahasiswa
from models.matakuliah import mataKuliah
from models.hasilstudi import hasilStudi


def siapkan_data_awal():
    pak_dosen = dosen(
        "Bpk. Ahmad", "19800101", "L",
        "ahmad@unsoed.ac.id", "dosen123", "081234",
        "FMIPA", "Matematika"
    )
    mba_tendik = tendik(
        "Mba Ayun", "19900202", "P",
        "ayun@unsoed.ac.id", "admin123", "08555",
        "FMIPA"
    )
    farhan = mahasiswa(
        "Farhan Raudatul", "H1D000", "L",
        "farhan@mhs.unsoed.ac.id", "rahasia123", "08999",
        "FMIPA", "Matematika"
    )
    farhan.status_pengajuan_ukt = False

    pak_dosen.tambah_anak_wali(farhan)

    daftar_matkul = [
        mataKuliah("Pemrograman Berorientasi Objek", "PBO123", 3, "Senin 08:00", pak_dosen),
        mataKuliah("Aljabar Abstrak", "ALJ101", 3, "Selasa 10:00", pak_dosen),
        mataKuliah("Metode Numerik", "MNM202", 3, "Rabu 13:00", pak_dosen),
    ]

    daftar_akun = [farhan, pak_dosen, mba_tendik]
    daftar_khs = {}

    return daftar_akun, daftar_matkul, daftar_khs


def ingin_kembali(nilai: str) -> bool:
    return nilai.strip().lower() in {"0", "batal", "kembali"}


def format_status_ukt(mhs) -> str:
    if mhs.status_pembayaran_ukt:
        return "LUNAS"
    if getattr(mhs, "status_pengajuan_ukt", False):
        return "MENUNGGU VERIFIKASI TENDIK"
    return "BELUM BAYAR / BELUM DIAJUKAN"


def proses_login(daftar_akun):
    print("\n" + "-" * 48)
    print("LOGIN AKUN (Ketik '0' atau 'batal' untuk kembali)")
    print("-" * 48)

    email = input("Masukkan Email / Akun (0 = Kembali) : ").strip()
    if email == "" or ingin_kembali(email):
        print("[i] Kembali ke portal utama.")
        return None

    password = input("Masukkan Password (0 = Kembali)    : ").strip()
    if ingin_kembali(password):
        print("[i] Kembali ke portal utama.")
        return None

    akun_cocok = next((u for u in daftar_akun if u.email == email), None)
    if akun_cocok is None:
        print("[-] Login gagal! Email atau password salah.")
        return None

    if akun_cocok.login(email, password):
        return akun_cocok

    return None


def daftar_akun_baru(daftar_akun):
    while True:
        print("\n" + "=" * 48)
        print("         REGISTRASI AKUN BARU SIAKAD")
        print("=" * 48)
        print("Pilih Peran Akun:")
        print("1. Mahasiswa")
        print("2. Dosen")
        print("3. Tendik")
        print("0. Kembali ke Portal Utama")

        peran = input("Pilihan peran: ").strip()
        if ingin_kembali(peran):
            print("[i] Kembali ke portal utama.")
            return

        if peran not in {"1", "2", "3"}:
            print("[-] Pilihan peran tidak valid.")
            continue

        print("\n(Ketik '0' atau 'batal' kapan saja pada isian teks untuk membatalkan)")
        nama = input("Nama Lengkap  : ").strip()
        if ingin_kembali(nama):
            print("[i] Registrasi dibatalkan, kembali ke menu peran.")
            continue

        jk = input("Jenis Kelamin (L/P): ").strip().upper()
        if ingin_kembali(jk):
            print("[i] Registrasi dibatalkan, kembali ke menu peran.")
            continue

        email = input("Email (Akun)  : ").strip()
        if ingin_kembali(email):
            print("[i] Registrasi dibatalkan, kembali ke menu peran.")
            continue

        password = input("Password (min. 8 karakter): ").strip()
        if ingin_kembali(password):
            print("[i] Registrasi dibatalkan, kembali ke menu peran.")
            continue

        no_hp = input("Nomor HP      : ").strip()
        if ingin_kembali(no_hp):
            print("[i] Registrasi dibatalkan, kembali ke menu peran.")
            continue

        fakultas = input("Fakultas      : ").strip()
        if ingin_kembali(fakultas):
            print("[i] Registrasi dibatalkan, kembali ke menu peran.")
            continue

        if not nama or not email or not password:
            print("[-] Nama, email, dan password wajib diisi.")
            continue

        if len(password) < 8:
            print("[-] Gagal: Password minimal 8 karakter.")
            continue

        if any(u.email.lower() == email.lower() for u in daftar_akun):
            print("[-] Gagal: Email sudah terdaftar.")
            continue

        if peran == "1":
            nim = input("NIM           : ").strip()
            if ingin_kembali(nim):
                print("[i] Registrasi dibatalkan, kembali ke menu peran.")
                continue
            jurusan = input("Jurusan/Prodi : ").strip()
            if ingin_kembali(jurusan):
                print("[i] Registrasi dibatalkan, kembali ke menu peran.")
                continue

            akun_baru = mahasiswa(nama, nim, jk, email, password, no_hp, fakultas, jurusan)
            akun_baru.status_pengajuan_ukt = False
            dosen_pertama = next((u for u in daftar_akun if isinstance(u, dosen)), None)
            if dosen_pertama:
                dosen_pertama.tambah_anak_wali(akun_baru)

        elif peran == "2":
            nip = input("NIP           : ").strip()
            if ingin_kembali(nip):
                print("[i] Registrasi dibatalkan, kembali ke menu peran.")
                continue
            jurusan = input("Jurusan/Prodi : ").strip()
            if ingin_kembali(jurusan):
                print("[i] Registrasi dibatalkan, kembali ke menu peran.")
                continue

            akun_baru = dosen(nama, nip, jk, email, password, no_hp, fakultas, jurusan)

        else:
            nip = input("NIP           : ").strip()
            if ingin_kembali(nip):
                print("[i] Registrasi dibatalkan, kembali ke menu peran.")
                continue

            akun_baru = tendik(nama, nip, jk, email, password, no_hp, fakultas)

        daftar_akun.append(akun_baru)
        print(f"[+] Akun '{email}' berhasil dibuat! Silakan pilih menu Login di portal utama.")
        return


def panel_utama_login(daftar_akun):
    while True:
        print("\n" + "=" * 48)
        print("      PORTAL MASUK & AKUN SIAKAD PBO")
        print("=" * 48)
        print("1. Login dengan Akun & Password")
        print("2. Daftar Akun Baru (Mahasiswa / Dosen / Tendik)")
        print("0. Keluar dari Program")

        pilih = input("Pilih menu: ").strip()

        if pilih == "0":
            print("Program dihentikan. Sampai jumpa!")
            return None

        elif pilih == "1":
            akun_login = proses_login(daftar_akun)
            if akun_login is not None:
                return akun_login

        elif pilih == "2":
            daftar_akun_baru(daftar_akun)

        else:
            print("[-] Pilihan tidak valid.")


def submenu_kelola_dan_ajukan_krs(mhs, daftar_matkul):
    if mhs.krs_saat_ini is None:
        print("[-] Anda belum membuat KRS. Silakan pilih 'Buat KRS Baru' terlebih dahulu.")
        input("\nTekan Enter untuk kembali ke menu mahasiswa...")
        return

    krs = mhs.krs_saat_ini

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

        if ingin_kembali(aksi):
            print("[i] Kembali ke menu mahasiswa.")
            break

        elif aksi == "1":
            if krs.status_pengajuan or krs.status_validasi:
                print("[-] KRS sudah diajukan atau divalidasi, mata kuliah tidak bisa ditambah.")
                continue
            if not daftar_matkul:
                print("[-] Belum ada mata kuliah tersedia.")
                continue

            print("\nDaftar Mata Kuliah Tersedia (0 = Kembali):")
            for i, mk in enumerate(daftar_matkul, start=1):
                print(f"  {i}. {mk.info_matkul()}")
            try:
                no = int(input("Pilih nomor mata kuliah (0 = Kembali): "))
                if no == 0:
                    print("[i] Batal menambah mata kuliah.")
                    continue
                if 1 <= no <= len(daftar_matkul):
                    mhs.ambil_matkul(daftar_matkul[no - 1])
                else:
                    print("[-] Nomor mata kuliah tidak valid.")
            except ValueError:
                print("[-] Input harus berupa angka.")

        elif aksi == "2":
            if krs.status_pengajuan or krs.status_validasi:
                print("[-] KRS sudah diajukan atau divalidasi, mata kuliah tidak bisa dihapus.")
                continue
            if not krs.daftar_matkul:
                print("[-] KRS masih kosong, tidak ada mata kuliah yang bisa dihapus.")
                continue

            print("\nMata Kuliah yang Sudah Diambil di KRS:")
            for i, mk in enumerate(krs.daftar_matkul, start=1):
                print(f"  {i}. {mk.info_matkul()}")

            kode = input("Masukkan Kode Mata Kuliah yang dihapus (0 = Kembali): ").strip()
            if ingin_kembali(kode):
                print("[i] Batal menghapus mata kuliah.")
                continue
            krs.hapus_matkul(kode)

        elif aksi == "3":
            if krs.status_validasi:
                print("[i] KRS sudah disetujui (di-ACC) oleh dosen wali.")
            elif krs.status_pengajuan:
                print("[i] KRS sudah diajukan dan sedang menunggu validasi dosen wali.")
            else:
                konfirmasi = input("Ajukan KRS ini ke dosen wali sekarang? (y = Ya, 0 = Kembali): ").strip().lower()
                if ingin_kembali(konfirmasi) or konfirmasi != "y":
                    print("[i] Pengajuan KRS dibatalkan.")
                    continue
                mhs.ajukan_krs()

        else:
            print("[-] Pilihan aksi tidak valid.")


def menu_mahasiswa(mhs, daftar_matkul, daftar_khs):
    while True:
        print("\n" + "=" * 48)
        print(f"MENU MAHASISWA | {mhs.nama} ({mhs.nim})")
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
            mhs.lihat_profil()
            input("\nTekan Enter untuk kembali ke menu mahasiswa...")

        elif pilihan == "2":
            print(f"[i] Status UKT: {format_status_ukt(mhs)}")
            input("\nTekan Enter untuk kembali ke menu mahasiswa...")

        elif pilihan == "3":
            if mhs.status_pembayaran_ukt:
                print(f"[i] Pembayaran UKT {mhs.nama} sudah berstatus LUNAS.")
            elif getattr(mhs, "status_pengajuan_ukt", False):
                print("[i] Pengajuan pembayaran UKT sudah dikirim. Menunggu verifikasi Tendik.")
            else:
                konfirmasi = input("Ajukan pembayaran UKT sekarang? (y = Ya, 0 = Kembali): ").strip().lower()
                if ingin_kembali(konfirmasi):
                    print("[i] Pengajuan UKT dibatalkan, kembali ke menu mahasiswa.")
                    continue
                if konfirmasi == "y":
                    if hasattr(mhs, "ajukan_pembayaran_ukt"):
                        mhs.ajukan_pembayaran_ukt()
                    else:
                        mhs.status_pengajuan_ukt = True
                        print(f"[+] Pengajuan pembayaran UKT {mhs.nama} berhasil dikirim. Menunggu verifikasi Tendik.")
                else:
                    print("[-] Pengajuan dibatalkan.")
            input("\nTekan Enter untuk kembali ke menu mahasiswa...")

        elif pilihan == "4":
            tahun = input("Tahun Ajar (contoh 2025/2026, 0 = Kembali): ").strip()
            if ingin_kembali(tahun):
                print("[i] Dibatalkan, kembali ke menu mahasiswa.")
                continue

            semester = input("Semester (Ganjil/Genap, 0 = Kembali)      : ").strip()
            if ingin_kembali(semester):
                print("[i] Dibatalkan, kembali ke menu mahasiswa.")
                continue

            mhs.buat_krs_baru(tahun, semester)
            if mhs.krs_saat_ini is not None:
                submenu_kelola_dan_ajukan_krs(mhs, daftar_matkul)
            else:
                input("\nTekan Enter untuk kembali ke menu mahasiswa...")

        elif pilihan == "5":
            submenu_kelola_dan_ajukan_krs(mhs, daftar_matkul)

        elif pilihan == "6":
            if mhs.krs_saat_ini:
                mhs.krs_saat_ini.cetak()
            else:
                print("[-] Belum ada KRS.")
            input("\nTekan Enter untuk kembali ke menu mahasiswa...")

        elif pilihan == "7":
            khs = daftar_khs.get(mhs.nim)
            if khs:
                khs.cetak_khs()
            else:
                print("[-] KHS belum tersedia.")
            input("\nTekan Enter untuk kembali ke menu mahasiswa...")

        elif pilihan == "8":
            pw_baru = input("Masukkan password baru (min. 8 karakter, 0 = Kembali): ")
            if ingin_kembali(pw_baru):
                print("[i] Ganti password dibatalkan, kembali ke menu mahasiswa.")
                continue
            mhs.password = pw_baru

        elif pilihan == "0":
            print("[i] Logout berhasil. Kembali ke portal utama.")
            break

        else:
            print("[-] Pilihan tidak valid.")


def menu_dosen(dsn, daftar_akun, daftar_matkul, daftar_khs):
    daftar_mhs = [u for u in daftar_akun if isinstance(u, mahasiswa)]

    while True:
        print("\n" + "=" * 48)
        print(f"MENU DOSEN | {dsn.nama} (NIP: {dsn.nip})")
        print("=" * 48)
        print("1. Lihat Profil")
        print("2. Lihat Daftar Mahasiswa & Status KRS")
        print("3. Validasi (ACC) KRS Mahasiswa")
        print("4. Input Nilai Mahasiswa ke KHS")
        print("5. Ganti Password")
        print("0. Logout / Kembali ke Portal")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            dsn.lihat_profil()
            input("\nTekan Enter untuk kembali ke menu dosen...")

        elif pilihan == "2":
            print("\nDaftar Mahasiswa:")
            if not daftar_mhs:
                print("  (Belum ada data mahasiswa)")
            for i, m in enumerate(daftar_mhs, start=1):
                if m.krs_saat_ini is None:
                    status_krs = "Belum buat KRS"
                elif m.krs_saat_ini.status_validasi:
                    status_krs = "Disetujui"
                elif m.krs_saat_ini.status_pengajuan:
                    status_krs = "Menunggu Validasi"
                else:
                    status_krs = "Draft"
                print(f"  {i}. {m.nama} ({m.nim}) | KRS: {status_krs}")
            input("\nTekan Enter untuk kembali ke menu dosen...")

        elif pilihan == "3":
            if not daftar_mhs:
                print("[-] Belum ada mahasiswa.")
                continue
            for i, m in enumerate(daftar_mhs, start=1):
                print(f"  {i}. {m.nama} ({m.nim})")
            try:
                no = int(input("Pilih nomor mahasiswa (0 = Kembali): "))
                if no == 0:
                    print("[i] Kembali ke menu dosen.")
                    continue
                if 1 <= no <= len(daftar_mhs):
                    dsn.validasi_krs_mahasiswa(daftar_mhs[no - 1])
                else:
                    print("[-] Nomor tidak valid.")
            except ValueError:
                print("[-] Masukkan angka yang valid.")

        elif pilihan == "4":
            if not daftar_mhs:
                print("[-] Belum ada mahasiswa.")
                continue
            for i, m in enumerate(daftar_mhs, start=1):
                print(f"  {i}. {m.nama} ({m.nim})")
            try:
                no_mhs = int(input("Pilih nomor mahasiswa (0 = Kembali): "))
                if no_mhs == 0:
                    print("[i] Kembali ke menu dosen.")
                    continue
                if not (1 <= no_mhs <= len(daftar_mhs)):
                    print("[-] Nomor tidak valid.")
                    continue

                target_mhs = daftar_mhs[no_mhs - 1]
                if target_mhs.krs_saat_ini is None or not target_mhs.krs_saat_ini.status_validasi:
                    print("[-] KRS mahasiswa belum dibuat atau belum disetujui.")
                    continue

                list_mk = target_mhs.krs_saat_ini.daftar_matkul
                if not list_mk:
                    print("[-] Tidak ada mata kuliah di KRS mahasiswa.")
                    continue

                print("\nMata Kuliah di KRS:")
                for j, mk in enumerate(list_mk, start=1):
                    print(f"  {j}. {mk.info_matkul()}")

                no_mk = int(input("Pilih nomor mata kuliah (0 = Kembali): "))
                if no_mk == 0:
                    print("[i] Kembali ke menu dosen.")
                    continue
                if not (1 <= no_mk <= len(list_mk)):
                    print("[-] Nomor mata kuliah tidak valid.")
                    continue

                huruf = input("Masukkan nilai huruf (A/B/C/D/E, 0 = Kembali): ").strip().upper()
                if ingin_kembali(huruf):
                    print("[i] Kembali ke menu dosen.")
                    continue
                if huruf not in {"A", "B", "C", "D", "E"}:
                    print("[-] Nilai huruf harus A, B, C, D, atau E.")
                    continue

                if target_mhs.nim not in daftar_khs:
                    krs_aktif = target_mhs.krs_saat_ini
                    daftar_khs[target_mhs.nim] = hasilStudi(
                        target_mhs, krs_aktif.tahunAjar, krs_aktif.semester
                    )

                dsn.input_nilai(target_mhs, daftar_khs[target_mhs.nim], list_mk[no_mk - 1], huruf)
            except ValueError:
                print("[-] Input harus berupa angka.")

        elif pilihan == "5":
            pw_baru = input("Masukkan password baru (min. 8 karakter, 0 = Kembali): ")
            if ingin_kembali(pw_baru):
                print("[i] Ganti password dibatalkan, kembali ke menu dosen.")
                continue
            dsn.password = pw_baru

        elif pilihan == "0":
            print("[i] Logout berhasil. Kembali ke portal utama.")
            break

        else:
            print("[-] Pilihan tidak valid.")


def menu_tendik(tdk, daftar_akun, daftar_matkul):
    daftar_mhs = [u for u in daftar_akun if isinstance(u, mahasiswa)]

    while True:
        print("\n" + "=" * 48)
        print(f"MENU TENDIK | {tdk.nama} (NIP: {tdk.nip})")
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
            tdk.lihat_profil()
            input("\nTekan Enter untuk kembali ke menu tendik...")

        elif pilihan == "2":
            print("\nStatus UKT Mahasiswa:")
            if not daftar_mhs:
                print("  (Belum ada data mahasiswa)")
            for i, m in enumerate(daftar_mhs, start=1):
                print(f"  {i}. {m.nama} ({m.nim}) -> {format_status_ukt(m)}")
            input("\nTekan Enter untuk kembali ke menu tendik...")

        elif pilihan == "3":
            if not daftar_mhs:
                print("[-] Belum ada mahasiswa.")
                continue
            for i, m in enumerate(daftar_mhs, start=1):
                print(f"  {i}. {m.nama} ({m.nim}) [{format_status_ukt(m)}]")
            try:
                no = int(input("Pilih nomor mahasiswa (0 = Kembali): "))
                if no == 0:
                    print("[i] Kembali ke menu tendik.")
                    continue
                if 1 <= no <= len(daftar_mhs):
                    mhs_target = daftar_mhs[no - 1]
                    if mhs_target.status_pembayaran_ukt:
                        print(f"[i] UKT mahasiswa {mhs_target.nama} sudah LUNAS.")
                    elif not getattr(mhs_target, "status_pengajuan_ukt", False):
                        print(f"[-] Mahasiswa {mhs_target.nama} belum mengajukan pembayaran UKT.")
                    else:
                        tdk.verifikasi_ukt_manual(mhs_target)
                        mhs_target.status_pengajuan_ukt = False
                else:
                    print("[-] Nomor tidak valid.")
            except ValueError:
                print("[-] Masukkan angka yang valid.")

        elif pilihan == "4":
            nama_mk = input("Nama Mata Kuliah (0 = Kembali) : ").strip()
            if ingin_kembali(nama_mk):
                print("[i] Kembali ke menu tendik.")
                continue
            kode_mk = input("Kode Mata Kuliah (0 = Kembali) : ").strip()
            if ingin_kembali(kode_mk):
                print("[i] Kembali ke menu tendik.")
                continue
            try:
                sks_input = input("Jumlah SKS (0 = Kembali)       : ").strip()
                if ingin_kembali(sks_input):
                    print("[i] Kembali ke menu tendik.")
                    continue
                sks = int(sks_input)
            except ValueError:
                print("[-] SKS harus berupa angka.")
                continue
            jadwal = input("Jadwal Kuliah (0 = Kembali)    : ").strip()
            if ingin_kembali(jadwal):
                print("[i] Kembali ke menu tendik.")
                continue

            daftar_dosen = [u for u in daftar_akun if isinstance(u, dosen)]
            if not daftar_dosen:
                print("[-] Belum ada data dosen pengampu.")
                continue

            print("\nPilih Dosen Pengampu (0 = Kembali):")
            for i, d in enumerate(daftar_dosen, start=1):
                print(f"  {i}. {d.nama} (NIP: {d.nip})")
            try:
                no_dsn = int(input("Nomor dosen pengampu (0 = Kembali): "))
                if no_dsn == 0:
                    print("[i] Kembali ke menu tendik.")
                    continue
                if 1 <= no_dsn <= len(daftar_dosen):
                    dosen_pengampu = daftar_dosen[no_dsn - 1]
                    daftar_matkul.append(mataKuliah(nama_mk, kode_mk, sks, jadwal, dosen_pengampu))
                    print(f"[+] Mata kuliah '{nama_mk}' ditambahkan (Dosen: {dosen_pengampu.nama}).")
                else:
                    print("[-] Nomor dosen tidak valid.")
            except ValueError:
                print("[-] Input harus berupa angka.")

        elif pilihan == "5":
            if not daftar_matkul:
                print("[-] Belum ada mata kuliah.")
                continue
            for i, mk in enumerate(daftar_matkul, start=1):
                print(f"  {i}. {mk.info_matkul()}")
            try:
                no = int(input("Pilih nomor mata kuliah (0 = Kembali): "))
                if no == 0:
                    print("[i] Kembali ke menu tendik.")
                    continue
                if 1 <= no <= len(daftar_matkul):
                    jadwal_baru = input("Jadwal baru (0 = Kembali): ").strip()
                    if ingin_kembali(jadwal_baru):
                        print("[i] Kembali ke menu tendik.")
                        continue
                    daftar_matkul[no - 1].ubah_jadwal(jadwal_baru)
                else:
                    print("[-] Nomor tidak valid.")
            except ValueError:
                print("[-] Masukkan angka yang valid.")

        elif pilihan == "6":
            pw_baru = input("Masukkan password baru (min. 8 karakter, 0 = Kembali): ")
            if ingin_kembali(pw_baru):
                print("[i] Ganti password dibatalkan, kembali ke menu tendik.")
                continue
            tdk.password = pw_baru

        elif pilihan == "0":
            print("[i] Logout berhasil. Kembali ke portal utama.")
            break

        else:
            print("[-] Pilihan tidak valid.")


def main():
    daftar_akun, daftar_matkul, daftar_khs = siapkan_data_awal()

    while True:
        pengguna = panel_utama_login(daftar_akun)
        if pengguna is None:
            break

        if isinstance(pengguna, mahasiswa):
            menu_mahasiswa(pengguna, daftar_matkul, daftar_khs)
        elif isinstance(pengguna, dosen):
            menu_dosen(pengguna, daftar_akun, daftar_matkul, daftar_khs)
        elif isinstance(pengguna, tendik):
            menu_tendik(pengguna, daftar_akun, daftar_matkul)


if __name__ == "__main__":
    main()