class hasilStudi:
    BOBOT_NILAI = {
        "A": 4.0,
        "B": 3.0,
        "C": 2.0,
        "D": 1.0,
        "E": 0.0,
    }

    def __init__(self, mahasiswa, tahun_ajar: str, semester: str):
        self.mahasiswa = mahasiswa
        self.tahunAjar = tahun_ajar
        self.semester = semester
        # Menyimpan pasangan {kode_mk: {"matkul": obj_mk, "huruf": "A", "bobot": 4.0}}
        self.daftar_nilai = {}

    def tambah_nilai(self, matkul, nilai_huruf: str):
        huruf = nilai_huruf.strip().upper()
        if huruf not in self.BOBOT_NILAI:
            print("[-] Nilai huruf tidak valid (harus A, B, C, D, atau E).")
            return

        self.daftar_nilai[matkul.kode_mk] = {
            "matkul": matkul,
            "huruf": huruf,
            "bobot": self.BOBOT_NILAI[huruf],
        }

    def hitung_ips(self) -> float:
        total_sks = 0
        total_mutu = 0.0

        for item in self.daftar_nilai.values():
            sks = item["matkul"].sks
            bobot = item["bobot"]
            total_sks += sks
            total_mutu += sks * bobot

        if total_sks == 0:
            return 0.0
        return round(total_mutu / total_sks, 2)

    def cetak_khs(self):
        print("\n" + "=" * 55)
        print(f"KARTU HASIL STUDI (KHS) - {self.semester.upper()} {self.tahunAjar}")
        print("=" * 55)
        print(f"Nama Mahasiswa : {self.mahasiswa.nama} ({self.mahasiswa.nim})")
        print(f"Program Studi  : {self.mahasiswa.jurusan}")
        print("-" * 55)

        if not self.daftar_nilai:
            print("  (Belum ada nilai yang diinput oleh dosen)")
        else:
            total_sks = 0
            for i, item in enumerate(self.daftar_nilai.values(), start=1):
                mk = item["matkul"]
                huruf = item["huruf"]
                bobot = item["bobot"]
                mutu = mk.sks * bobot
                total_sks += mk.sks
                print(f"  {i}. [{mk.kode_mk}] {mk.nama_mk} ({mk.sks} SKS) | Nilai: {huruf} | Mutu: {mutu:.1f}")

            print("-" * 55)
            print(f"Total SKS Lulus : {total_sks} SKS")
            print(f"IP Semester     : {self.hitung_ips():.2f}")

        print("=" * 55)