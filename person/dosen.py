from person.pengguna import Pengguna

class dosen(Pengguna):
    def __init__(self, nama: str, nip: str, jenis_kelamin: str, email: str, password: str, nomor_hp: str, fakultas: str, jurusan: str):
        super().__init__(nama, jenis_kelamin, email, password, nomor_hp, fakultas, jurusan)
        self.nip = nip
        self.mahasiswa_bimbingan = []

    def tambah_anak_wali(self, mhs):
        self.mahasiswa_bimbingan.append(mhs)
        print(f"[+] Mahasiswa {mhs.nama} ditambahkan sebagai anak wali Dosen {self.nama}.")

    def validasi_krs_mahasiswa(self, mhs):
        if mhs.krs_saat_ini is not None and mhs.krs_saat_ini.status_pengajuan:
            mhs.krs_saat_ini.status_validasi = True
            print(f"[+] KRS milik {mhs.nama} telah di-ACC oleh Dosen {self.nama}.")
        else:
            print(f"[-] KRS {mhs.nama} belum diajukan atau belum dibuat.")

    def input_nilai(self, mhs, khs, mk, nilai_huruf: str):
        khs.tambah_nilai(mk, nilai_huruf)
        print(f"[+] Dosen {self.nama} memberikan nilai {nilai_huruf} untuk {mhs.nama} pada matkul {mk.namaMK}.")