from person.dosen import dosen
from person.tendik import tendik
from person.mahasiswa import mahasiswa
from models.matakuliah import mataKuliah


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


def proses_login(daftar_akun):
    print("\n" + "-" * 48)
    print("LOGIN AKUN (Ketik '0' atau 'batal' untuk kembali)")
    print("-" * 48)

    email = input("Masukkan Email / Akun (0 = Kembali) : ").strip()
    if email == "" or ingin_kembali(email):
        return None

    password = input("Masukkan Password (0 = Kembali)    : ").strip()
    if ingin_kembali(password):
        return None

    akun_cocok = next((u for u in daftar_akun if u.email == email), None)
    if akun_cocok and akun_cocok.login(email, password):
        return akun_cocok

    print("[-] Login gagal! Email atau password salah.")
    return None


def daftar_akun_baru(daftar_akun):
    while True:
        print("\n" + "=" * 48)
        print("         REGISTRASI AKUN BARU SIAKAD")
        print("=" * 48)
        print("1. Mahasiswa | 2. Dosen | 3. Tendik | 0. Kembali")

        peran = input("Pilihan peran: ").strip()
        if ingin_kembali(peran):
            return
        if peran not in {"1", "2", "3"}:
            print("[-] Pilihan peran tidak valid.")
            continue

        nama = input("Nama Lengkap  : ").strip()
        if ingin_kembali(nama):
            continue
        jeniskelamin = input("Jenis Kelamin (L/P): ").strip().upper()
        if jeniskelamin not in {"L", "P"}:
            print("[-] Jenis kelamin harus L atau P.")
            continue
        email = input("Email (Akun)  : ").strip()
        if ingin_kembali(email):
            continue
        password = input("Password (min. 8 karakter): ").strip()
        if len(password) < 8:
            print("[-] Gagal: Password minimal 8 karakter.")
            continue
        no_hp = input("Nomor HP      : ").strip()
        fakultas = input("Fakultas      : ").strip()

        if any(u.email.lower() == email.lower() for u in daftar_akun):
            print("[-] Gagal: Email sudah terdaftar.")
            continue

        if peran == "1":
            nim = input("NIM           : ").strip()
            jurusan = input("Jurusan/Prodi : ").strip()
            akun_baru = mahasiswa(nama, nim, jeniskelamin, email, password, no_hp, fakultas, jurusan)
            dosen_pertama = next((u for u in daftar_akun if isinstance(u, dosen)), None)
            if dosen_pertama:
                dosen_pertama.tambah_anak_wali(akun_baru)
        elif peran == "2":
            nip = input("NIP           : ").strip()
            jurusan = input("Jurusan/Prodi : ").strip()
            akun_baru = dosen(nama, nip, jeniskelamin, email, password, no_hp, fakultas, jurusan)
        else:
            nip = input("NIP           : ").strip()
            akun_baru = tendik(nama, nip, jeniskelamin, email, password, no_hp, fakultas)

        daftar_akun.append(akun_baru)
        print(f"[+] Akun '{email}' berhasil dibuat! Silakan login.")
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
            akun = proses_login(daftar_akun)
            if akun is not None:
                return akun
        elif pilih == "2":
            daftar_akun_baru(daftar_akun)
        else:
            print("[-] Pilihan tidak valid.")


def main():
    daftar_akun, daftar_matkul, daftar_khs = siapkan_data_awal()

    while True:
        pengguna = panel_utama_login(daftar_akun)
        if pengguna is None:
            break

        # Polymorphism murni: tanpa if-elif isinstance(), otomatis memanggil menu sesuai peran
        pengguna.tampilkan_menu(daftar_akun, daftar_matkul, daftar_khs)


if __name__ == "__main__":
    main()