class Mahsulot:
    def __init__(self, nom, narx, miqdor):
        self.nom = nom
        self.narx = narx
        self.miqdor = miqdor


class Dokon:
    def __init__(self, mahsulot_roy):
        self.mahsulot_roy = mahsulot_roy

    def mahsulot_qosh(self, mah):
        self.mahsulot_roy.append(mah)

    def umumiy_qiymat(self):
        res = 0
        for m in self.mahsulot_roy:
            res += m.narx * m.miqdor

        return res


m1 = Mahsulot('Olma', 200000, 10)
m2 = Mahsulot('Olcha', 250000, 4)
m3 = Mahsulot('Olma', 200000, 10)

mah_roy = [m1, m2, m3]

d = Dokon(mah_roy)

m4 = Mahsulot('Pista', 50000, 2)
d.mahsulot_qosh(m4)

nat = d.umumiy_qiymat()
print(nat)
