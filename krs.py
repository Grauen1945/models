class KRS:
    def __init__(self, tahunAjar: str, semester: str):
        self.tahunAjar = tahunAjar
        self.semester = semester
        self.daftar_matkul = []
        self.totalSKS = 0
        self.status_pengajuan = False
        self.status_validasi = False

    def tambah_matkul(self, mk):
        if self.totalSKS + mk.jumlahSKS <= 24:
            self.daftar_matkul.append(mk)
            self.totalSKS += mk.jumlahSKS
            print(f"[+] {mk.namaMK} ditambahkan ke KRS. (Total: {self.totalSKS} SKS)")
        else:
            print("Gagal: SKS melebihi batas maksimal (24 SKS)!")

    def hapus_matkul(self, kodeMK : str):
        for mk in self.daftar_matkul:
            if mk.kodeMK == kodeMK:
                self.daftar_matkul.remove(mk)
                self.totalSKS -= mk.jumlahSKS
                print(f"[+] {mk.namaMK} dihapus dari KRS.")
                return
        print("[-] Matkul tidak ditemukan di KRS.")

    def ajukan_validasi(self):
        if self.totalSKS > 0:
            self.status_pengajuan = True
            print("[+] KRS berhasil diajukan ke Dosen PA.")
        else:
            print("[-] KRS kosong, tidak bisa diajukan.")

    def cetak(self):
        status = "Disetujui" if self.status_validasi else "Belum Disetujui (Draft)"
        print(f"\n--- KRS Semester {self.semester} {self.tahunAjar} ---")
        print(f"Status: {status}")
        for mk in self.daftar_matkul:
            print(f"- {mk.info_matkul()}")
        print(f"Total SKS: {self.totalSKS}\n")