class mataKuliah:
    def __init__(self, nama_mk: str, kode_mk: str, sks: int, jadwal: str, dosen_pengampu):
        self.nama_mk = nama_mk
        self.kode_mk = kode_mk.upper()
        self.sks = sks
        self.jadwal = jadwal
        self.dosen_pengampu = dosen_pengampu

    def info_matkul(self) -> str:
        nama_dosen = self.dosen_pengampu.nama if self.dosen_pengampu else "-"
        return f"[{self.kode_mk}] {self.nama_mk} ({self.sks} SKS) | Jadwal: {self.jadwal} | Dosen: {nama_dosen}"

    def ubah_jadwal(self, jadwal_baru: str):
        self.jadwal = jadwal_baru
        print(f"[+] Jadwal MK '{self.nama_mk}' berhasil diubah menjadi: {self.jadwal}")