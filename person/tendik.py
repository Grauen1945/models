from person.pengguna import Pengguna

class tendik(Pengguna):
    def __init__(self, nama: str, nip: str, jenis_kelamin: str, email: str, password: str, nomor_hp: str, fakultas: str):
        super().__init__(nama, jenis_kelamin, email, password, nomor_hp, fakultas, None)
        self.nip = nip

    def verifikasi_ukt_manual(self, mhs):
        if mhs.status_pembayaran_ukt:
            print(f"[i] UKT mahasiswa {mhs.nama} sudah berstatus LUNAS.")
            return
        if not getattr(mhs, "status_pengajuan_ukt", False):
            print(f"[-] Mahasiswa {mhs.nama} belum mengajukan pembayaran UKT.")
            return
        mhs.status_pengajuan_ukt = False
        mhs.status_pembayaran_ukt = True
        print(f"[+] Admin Tendik {self.nama} memverifikasi pembayaran UKT mahasiswa {mhs.nama}.")