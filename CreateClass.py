class PeregiPanjang:
    def __init__(self, Panjang, Lebar):
        self.Panjang = Panjang
        self.Lebar = Lebar
    
    def keliling(self):
        return 2 * (self.Panjang * self.Lebar)

    def luas(self):
        return self.Panjang*self.Lebar

    def __str__(self):
        return f"Persegi panjang, panjang {self.Panjang} cm, dan lebar {self.Lebar} cm"

try:
    panjang_input = int(input("Masukkan panjang (cm):"))
    lebar_input = int(input("Masukkan Lebar (cm):"))

    pp = PeregiPanjang(panjang_input, lebar_input)
    print("Keliling:", PP.keliling(), "cm")
    print("Luas:", PP.luas(), "cm^2")

except ValueError:
     print("Input harus berupa angka.")