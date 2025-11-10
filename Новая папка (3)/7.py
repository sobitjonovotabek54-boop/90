# 1
def tashqi_funk(name="otabek"):
    def ichki_funk():
        print("Salom, bu ichki funksiyadan chiqqan xabar!")
    ichki_funk()

tashqi_funk()


# 2
yuzasi = lambda a, h: 0.5 * a * h
print("Uchburchak yuzasi:", yuzasi(15, 10))


# 3
sonlar = [-3, 5, -7, 9, 0, -1, 4]
musbatlar = list(filter(lambda x: x >= 0, sonlar))
print("Musbat sonlar:", musbatlar)


# 4
sozlar = ['otabek', 'IT', 'futbol']
katta = list(map(lambda x: x.upper(), sozlar))
print("Katta harflar:", katta)


# 5
ismlar = ['saidansaf', 'azizbek', 'behruz', 'islom']
tartiblangan = sorted(ismlar, key=lambda x: len(x))
print("Ismlar uzunligi bo‘yicha tartiblangan:", tartiblangan)