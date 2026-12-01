from abc import ABC, abstractmethod

class Pengguna(ABC):
    def __init__(self, nama, nomor_id, jeniskelamin, email, password, no_hp):
        self.nama = nama
        self.nomor_id = nomor_id
        self.jeniskelamin = jeniskelamin
        self.email = email
        self.__password = password
        self.no_hp = no_hp

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, pw_baru):
        if len(pw_baru) < 8:
            print("[-] Gagal: Password minimal 8 karakter.")
        else:
            self.__password = pw_baru
            print("[+] Password berhasil diperbarui.")

    def login(self, email, password):
        return self.email == email and self.__password == password

    @abstractmethod
    def lihat_profil(self):
        pass

    @abstractmethod
    def tampilkan_menu(self, daftar_akun, daftar_matkul, daftar_khs):
        pass