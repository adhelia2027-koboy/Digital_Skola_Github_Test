"""
main.py

File utama untuk tugas Digital Skola Github Test.

Isi file:
1. Function jumlahkan
2. Class Angka
"""


def jumlahkan(num_1: int, num_2: int = 10) -> int:
    """
    Menjumlahkan dua angka integer.

    Parameters:
    num_1 (int): Angka pertama.
    num_2 (int): Angka kedua. Default-nya adalah 10.

    Returns:
    int: Hasil penjumlahan num_1 dan num_2.
    """
    hasil = num_1 + num_2
    return hasil


class Angka:
    """
    Class Angka digunakan untuk menyimpan sebuah nilai integer
    dalam atribut number.
    """

    def __init__(self, number: int):
        """
        Constructor untuk menginisialisasi object Angka.

        Parameters:
        number (int): Nilai awal yang akan disimpan
                      ke dalam atribut self.number.
        """
        self.number = number

    def add_new(self, other_num: int):
        """
        Menambahkan nilai baru ke atribut number.

        Method ini memanggil function jumlahkan untuk menjumlahkan
        atribut self.number dengan parameter other_num.
        Hasil penjumlahan kemudian disimpan kembali sebagai nilai baru
        dari atribut self.number.

        Parameters:
        other_num (int): Angka yang akan ditambahkan ke self.number.
        """
        self.number = jumlahkan(self.number, other_num)


# Contoh penggunaan sederhana
# Bagian ini hanya berjalan jika file main.py dijalankan langsung.
if __name__ == "__main__":
    angka = Angka(5)

    print("Nilai awal:", angka.number)

    angka.add_new(7)

    print("Nilai setelah ditambahkan:", angka.number)
