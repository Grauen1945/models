class Pengguna:
  def __init__(self, nama: str, jenis_kelamin: str, email: str, password: str, nomor_hp: str, fakultas: str, jurusan: str):
    self.nama = nama
    self.jenis_kelamin = jenis_kelamin
    self.email = email
    self.__password = password
    self._nomor_hp = nomor_hp
    self.fakultas = fakultas
    self.jurusan = jurusan

  @property
  def password(self) -> str:
        return self.__password
  @password.setter
  def password(self, password_baru: str):
        if len(password_baru) >= 8:
            self.__password = password_baru
            print("\n[+] Password berhasil diubah.")
        else:
            print("\n[-] Gagal: Password baru harus minimal 8 karakter!")

  def login(self, input_email: str, input_password: str) -> bool:
        if self.email == input_email and self.__password == input_password:
            print(f"\n Login berhasil! Selamat datang, {self.nama}")
            return True
        else:
            print("\n Login gagal! Email atau password salah.")
            return False

  def lihat_profil(self):
        print(f"--- PROFIL PENGGUNA ---")
        print(f"Nama     : {self.nama}")
        print(f"Email    : {self.email}")
        print(f"Fakultas & Jurusan  : Fakultas : {self.fakultas}. \n Jurusan :{self.jurusan if self.jurusan else '-'}")