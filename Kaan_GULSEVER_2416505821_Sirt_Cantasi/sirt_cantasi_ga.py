# -*- coding: utf-8 -*-
"""
Sirt Cantasi (0/1 Knapsack) Problemi - Genetik Algoritma
Sezgisel Eniyileme dersi proje odevi

Veri seti: P08 (24 esya)
Kaynak: Kreher, D.L. & Stinson, D.R. (1998). Combinatorial Algorithms:
Generation, Enumeration and Search. CRC Press.
(John Burkardt, FSU "KNAPSACK_01" veri seti sayfasi uzerinden)

Not: Genetik algoritma icin hazir kutuphane kullanilmadi.
Sadece Python'un kendi 'random' modulu kullanildi.
"""

import random

# ----------------------------------------------------------------
# VERI SETI (P08)
# ----------------------------------------------------------------
KAPASITE = 6404180

AGIRLIKLAR = [382745, 799601, 909247, 729069, 467902, 44328, 34610, 698150,
              823460, 903959, 853665, 551830, 610856, 670702, 488960, 951111,
              323046, 446298, 931161, 31385, 496951, 264724, 224916, 169684]

DEGERLER = [825594, 1677009, 1676628, 1523970, 943972, 97426, 69666, 1296457,
            1679693, 1902996, 1844992, 1049289, 1252836, 1319836, 953277, 2067538,
            675367, 853655, 1826027, 65731, 901489, 577243, 466257, 369261]

# Literaturde verilen optimum cozum (karsilastirma icin)
OPTIMUM_COZUM = [1, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1]
OPTIMUM_DEGER = 13549094

ESYA_SAYISI = len(AGIRLIKLAR)


# ----------------------------------------------------------------
# 1) KROMOZOM SINIFI
# Ikili (binary) kromozom: gen = 1 ise esya cantaya alinir, 0 ise alinmaz
# ----------------------------------------------------------------
class Kromozom:
    def __init__(self, genler=None):
        if genler is None:
            genler = [random.randint(0, 1) for _ in range(ESYA_SAYISI)]
        self.genler = genler
        self.uygunluk = 0

    def toplam_agirlik(self):
        return sum(a for a, g in zip(AGIRLIKLAR, self.genler) if g == 1)

    def toplam_deger(self):
        return sum(d for d, g in zip(DEGERLER, self.genler) if g == 1)

    def gecerli_mi(self):
        return self.toplam_agirlik() <= KAPASITE

    def __str__(self):
        return "".join(str(g) for g in self.genler)


# ----------------------------------------------------------------
# 2) BASLANGIC POPULASYONU SINIFI
# ----------------------------------------------------------------
class Populasyon:
    def __init__(self, boyut):
        self.bireyler = [Kromozom() for _ in range(boyut)]

    def en_iyi(self):
        return max(self.bireyler, key=lambda k: k.uygunluk)


# ----------------------------------------------------------------
# 3) UYGUNLUK FONKSIYONU SINIFI
# Iki secenek var:
#  a) Onarim (varsayilan): kapasiteyi asan kromozomdan esya cikarilir
#  b) Ceza: uygunluk = deger - ceza_katsayisi * asim_miktari
# ----------------------------------------------------------------
class Uygunluk:
    def __init__(self, ceza_katsayisi=10, onarim=True):
        self.ceza_katsayisi = ceza_katsayisi
        self.onarim = onarim

    def onar(self, kromozom):
        # Onarim: kapasite asiliyorsa deger/agirlik orani en dusuk esyayi cikar
        secili = [i for i in range(ESYA_SAYISI) if kromozom.genler[i] == 1]
        secili.sort(key=lambda i: DEGERLER[i] / AGIRLIKLAR[i])
        while kromozom.toplam_agirlik() > KAPASITE:
            kromozom.genler[secili.pop(0)] = 0

    def hesapla(self, kromozom):
        if self.onarim:
            self.onar(kromozom)
        deger = kromozom.toplam_deger()
        agirlik = kromozom.toplam_agirlik()
        asim = max(0, agirlik - KAPASITE)
        sonuc = deger - self.ceza_katsayisi * asim
        kromozom.uygunluk = max(sonuc, 0)   # negatif olmasin (rulet icin)
        return kromozom.uygunluk


# ----------------------------------------------------------------
# 4) SECIM SINIFI (turnuva ve rulet tekerlegi)
# ----------------------------------------------------------------
class Secim:
    def __init__(self, yontem="turnuva", turnuva_boyutu=3):
        self.yontem = yontem
        self.turnuva_boyutu = turnuva_boyutu

    def sec(self, populasyon):
        if self.yontem == "turnuva":
            adaylar = random.sample(populasyon.bireyler, self.turnuva_boyutu)
            return max(adaylar, key=lambda k: k.uygunluk)
        else:  # rulet
            toplam = sum(k.uygunluk for k in populasyon.bireyler)
            if toplam == 0:
                return random.choice(populasyon.bireyler)
            r = random.uniform(0, toplam)
            birikim = 0
            for k in populasyon.bireyler:
                birikim += k.uygunluk
                if birikim >= r:
                    return k
            return populasyon.bireyler[-1]


# ----------------------------------------------------------------
# 5) CAPRAZLAMA SINIFI (tek noktali caprazlama)
# ----------------------------------------------------------------
class Caprazlama:
    def __init__(self, oran=0.8):
        self.oran = oran

    def caprazla(self, ebeveyn1, ebeveyn2):
        if random.random() < self.oran:
            nokta = random.randint(1, ESYA_SAYISI - 1)
            cocuk1 = ebeveyn1.genler[:nokta] + ebeveyn2.genler[nokta:]
            cocuk2 = ebeveyn2.genler[:nokta] + ebeveyn1.genler[nokta:]
        else:
            cocuk1 = ebeveyn1.genler[:]
            cocuk2 = ebeveyn2.genler[:]
        return Kromozom(cocuk1), Kromozom(cocuk2)


# ----------------------------------------------------------------
# 6) MUTASYON SINIFI (bit cevirme)
# ----------------------------------------------------------------
class Mutasyon:
    def __init__(self, oran=0.02):
        self.oran = oran

    def mutasyona_ugrat(self, kromozom):
        for i in range(ESYA_SAYISI):
            if random.random() < self.oran:
                kromozom.genler[i] = 1 - kromozom.genler[i]
        return kromozom


# ----------------------------------------------------------------
# GENETIK ALGORITMA
# ----------------------------------------------------------------
def genetik_algoritma(pop_boyutu=100, nesil_sayisi=200, caprazlama_orani=0.8,
                      mutasyon_orani=0.02, ceza_katsayisi=10, onarim=True,
                      secim_yontemi="turnuva", seed=9, yazdir=False):
    random.seed(seed)
    uygunluk = Uygunluk(ceza_katsayisi, onarim)
    secim = Secim(secim_yontemi)
    caprazlama = Caprazlama(caprazlama_orani)
    mutasyon = Mutasyon(mutasyon_orani)

    pop = Populasyon(pop_boyutu)
    for k in pop.bireyler:
        uygunluk.hesapla(k)

    en_iyi_gecmis = []      # her nesildeki en iyi uygunluk
    ortalama_gecmis = []    # her nesildeki ortalama uygunluk
    en_iyi_birey = Kromozom([0] * ESYA_SAYISI)   # bos canta (gecerli baslangic)
    for k in pop.bireyler:
        if k.gecerli_mi() and k.toplam_deger() > en_iyi_birey.toplam_deger():
            en_iyi_birey = Kromozom(k.genler[:])

    for nesil in range(nesil_sayisi):
        yeni_bireyler = [Kromozom(pop.en_iyi().genler[:])]   # elitizm: en iyi 1 birey korunur
        while len(yeni_bireyler) < pop_boyutu:
            e1 = secim.sec(pop)
            e2 = secim.sec(pop)
            c1, c2 = caprazlama.caprazla(e1, e2)
            yeni_bireyler.append(mutasyon.mutasyona_ugrat(c1))
            if len(yeni_bireyler) < pop_boyutu:
                yeni_bireyler.append(mutasyon.mutasyona_ugrat(c2))
        pop.bireyler = yeni_bireyler
        for k in pop.bireyler:
            uygunluk.hesapla(k)

        enb = pop.en_iyi()
        # sadece kapasiteyi asmayan (gecerli) cozumleri en iyi olarak sakla
        if enb.gecerli_mi() and enb.toplam_deger() > en_iyi_birey.toplam_deger():
            en_iyi_birey = Kromozom(enb.genler[:])
        en_iyi_gecmis.append(enb.uygunluk)
        ortalama_gecmis.append(sum(k.uygunluk for k in pop.bireyler) / pop_boyutu)

        if yazdir and (nesil % 10 == 0 and nesil <= 60 or nesil == nesil_sayisi - 1):
            print(f"Nesil {nesil:3d} | En iyi uygunluk: {enb.uygunluk:>10,} | "
                  f"Ortalama: {ortalama_gecmis[-1]:>12,.0f}")

    return en_iyi_birey, en_iyi_gecmis, ortalama_gecmis


# ----------------------------------------------------------------
# REFERANS YONTEM: Acgozlu (Greedy) - deger/agirlik oranina gore
# ----------------------------------------------------------------
def acgozlu_yontem():
    sira = sorted(range(ESYA_SAYISI), key=lambda i: DEGERLER[i] / AGIRLIKLAR[i], reverse=True)
    genler = [0] * ESYA_SAYISI
    agirlik = 0
    for i in sira:
        if agirlik + AGIRLIKLAR[i] <= KAPASITE:
            genler[i] = 1
            agirlik += AGIRLIKLAR[i]
    return Kromozom(genler)


if __name__ == "__main__":
    print("=" * 66)
    print(" SIRT CANTASI PROBLEMI - GENETIK ALGORITMA")
    print(f" Esya sayisi: {ESYA_SAYISI}   Kapasite: {KAPASITE:,}")
    print("=" * 66)

    en_iyi, _, _ = genetik_algoritma(yazdir=True)

    print("-" * 66)
    print(f"En iyi kromozom : {en_iyi}")
    print(f"Toplam deger    : {en_iyi.toplam_deger():,}")
    print(f"Toplam agirlik  : {en_iyi.toplam_agirlik():,}  (kapasite {KAPASITE:,})")
    print(f"Kisitlar saglaniyor mu? : {'EVET' if en_iyi.gecerli_mi() else 'HAYIR'}")

    g = acgozlu_yontem()
    print("-" * 66)
    print(f"Acgozlu yontem degeri  : {g.toplam_deger():,}")
    print(f"Literatur optimumu     : {OPTIMUM_DEGER:,}")
    print(f"GA / Optimum           : %{100 * en_iyi.toplam_deger() / OPTIMUM_DEGER:.2f}")

    print("-" * 66)
    print("10 farkli seed ile kosum:")
    sonuclar = []
    for s in range(1, 11):
        b, _, _ = genetik_algoritma(seed=s)
        sonuclar.append(b.toplam_deger())
        print(f"  Seed {s:2d}: {b.toplam_deger():,}")
    print(f"  Ortalama: {sum(sonuclar) / len(sonuclar):,.0f}   En iyi: {max(sonuclar):,}   "
          f"Optimuma ulasan: {sonuclar.count(OPTIMUM_DEGER)}/10")
    print("=" * 66)
