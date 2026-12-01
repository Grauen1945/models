class KRS:
    MAX_SKS = 24

    def __init__(self, mahasiswa, tahun_ajar: str, semester: str):
        self.mahasiswa = mahasiswa
        self.tahunAjar = tahun_ajar
        self.semester = semester
        self.daftar_matkul = []
        self.status_pengajuan = False
        self.status_validasi = False

    def hitung_total_sks(self) -> int:
        return sum(mk.sks for mk in self.daftar_matkul)

    def tambah_matkul(self, matkul):
        if self.status_pengajuan or self.status_validasi:
            print("[-] KRS sudah diajukan/divalidasi, tidak bisa menambah mata kuliah.")
            return

        if any(mk.kode_mk == matkul.kode_mk for mk in self.daftar_matkul):
            print(f"[-] Mata kuliah '{matkul.nama_mk}' ({matkul.kode_mk}) sudah ada di KRS.")
            return

        if self.hitung_total_sks() + matkul.sks > self.MAX_SKS:
            print(f"[-] Gagal: Total SKS melebihi batas maksimal ({self.MAX_SKS} SKS).")
            return

        self.daftar_matkul.append(matkul)
        print(f"[+] Berhasil menambahkan '{matkul.nama_mk}' ({matkul.sks} SKS) ke KRS.")

    def hapus_matkul(self, kode_mk: str):
        if self.status_pengajuan or self.status_validasi:
            print("[-] KRS sudah diajukan/divalidasi, tidak bisa menghapus mata kuliah.")
            return

        kode_target = kode_mk.strip().upper()
        for mk in self.daftar_matkul:
            if mk.kode_mk == kode_target:
                self.daftar_matkul.remove(mk)
                print(f"[+] Mata kuliah '{mk.nama_mk}' ({mk.kode_mk}) berhasil dihapus dari KRS.")
                return

        print(f"[-] Kode mata kuliah '{kode_mk}' tidak ditemukan di KRS.")

    def ajukan(self):
        if not self.daftar_matkul:
            print("[-] Gagal mengajukan: KRS masih kosong, pilih minimal 1 mata kuliah.")
            return
        self.status_pengajuan = True
        print(f"[+] KRS {self.mahasiswa.nama} berhasil diajukan ke dosen wali.")

    def cetak(self):
        if self.status_validasi:
            status = "DISETUJUI (ACC)"
        elif self.status_pengajuan:
            status = "MENUNGGU VALIDASI DOSEN"
        else:
            status = "DRAFT (BELUM DIAJUKAN)"

        print("\n" + "=" * 55)
        print(f"KARTU RENCANA STUDI (KRS) - {self.semester.upper()} {self.tahunAjar}")
        print("=" * 55)
        print(f"Nama Mahasiswa : {self.mahasiswa.nama} ({self.mahasiswa.nim})")
        print(f"Program Studi  : {self.mahasiswa.jurusan}")
        print(f"Status KRS     : {status}")
        print("-" * 55)

        if not self.daftar_matkul:
            print("  (Belum ada mata kuliah yang diambil)")
        else:
            for i, mk in enumerate(self.daftar_matkul, start=1):
                print(f"  {i}. {mk.info_matkul()}")

        print("-" * 55)
        print(f"Total SKS Diambil : {self.hitung_total_sks()} / {self.MAX_SKS} SKS")
        print("=" * 55)