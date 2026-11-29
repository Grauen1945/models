class mataKuliah:
  def __init__(self, namaMK: str, kodeMK: str, jumlahSKS: int, jadwal: str, dosenPengampu):
    self.namaMK = namaMK
    self.kodeMK = kodeMK
    self.jumlahSKS = jumlahSKS
    self.jadwal = jadwal
    self.dosenPengampu = dosenPengampu

  def info_matkul(self) -> str:
        return f"[{self.kodeMK}] {self.namaMK} - {self.jumlahSKS} SKS ({self.jadwal}) by {self.dosenPengampu.nama}"

  def ubah_jadwal(self, jadwal_baru: str):
        self.jadwal = jadwal_baru
        print(f"Jadwal {self.namaMK} diubah menjadi {self.jadwal}")