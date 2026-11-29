class hasilStudi:
    def __init__(self, mhs, tahunAjar, semester):
        self.mhs = mhs
        self.tahunAjar = tahunAjar
        self.semester = semester
        self.daftar_nilai = {}
        self.totalSKS = 0
        self.ip_semester = 0.0

    def tambah_nilai(self, mk, nilai_huruf):
        self.daftar_nilai[mk] = nilai_huruf
        self.totalSKS += mk.jumlahSKS
        self.hitung_ip()

    def hitung_ip(self):
        bobot = {"A": 4, "B": 3, "C": 2, "D": 1, "E": 0}
        total_bobot = 0
        for mk, huruf in self.daftar_nilai.items():
            total_bobot += (bobot.get(huruf, 0) * mk.jumlahSKS)

        if self.totalSKS > 0:
            self.ip_semester = total_bobot / self.totalSKS

    def cetak_khs(self):
        print(f"\n--- KHS {self.mhs.nama} (Semester {self.semester} {self.tahunAjar}) ---")
        for mk, huruf in self.daftar_nilai.items():
            print(f"{mk.kodeMK} | {mk.namaMK.ljust(30)} | {mk.jumlahSKS} SKS | Nilai: {huruf}")
        print(f"Total SKS  : {self.totalSKS}")
        print(f"IP Semester: {round(self.ip_semester, 2)}")