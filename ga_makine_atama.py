# Sezgisel En İyileme - Proje 5: İşlerin Makinelere Atanması
# 18 işi 3 makineye genetik algoritma ile dağıtıyoruz, amaç en geç biten makinenin süresini (Cmax) azaltmak

import random

is_sureleri = [12, 7, 18, 5, 14, 9, 20, 11, 6, 16, 8, 13, 17, 4, 15, 10, 19, 21]
is_sayisi = len(is_sureleri)
makine_sayisi = 3

toplam_sure = 0
for s in is_sureleri:
    toplam_sure = toplam_sure + s

# alt sınır: yük 3 makineye tam eşit bölünse bile cmax toplam/3'ün altına inemez
alt_sinir = (toplam_sure + makine_sayisi - 1) // makine_sayisi
en_uzun_is = 0
for s in is_sureleri:
    if s > en_uzun_is:
        en_uzun_is = s
if en_uzun_is > alt_sinir:
    alt_sinir = en_uzun_is

pop_boyutu = 30
nesil_sayisi = 100
caprazlama_orani = 0.9
mutasyon_orani = 0.05
turnuva_k = 3
tohumlar = [1, 2, 3, 4, 5]
mutasyon_oranlari = [0.01, 0.05, 0.10, 0.20]
pop_boyutlari = [10, 30, 50]


# uygunluk fonksiyonu: her makinenin toplam yükünü bulur, en büyük yük cmax oluyor
# cmax ne kadar küçükse çözüm o kadar iyi
class UygunlukFonksiyonu:

    def makine_yukleri(self, genler):
        yukler = []
        for m in range(makine_sayisi):
            yukler.append(0)
        for i in range(is_sayisi):
            makine = genler[i]
            yukler[makine - 1] = yukler[makine - 1] + is_sureleri[i]
        return yukler

    def hesapla(self, genler):
        yukler = self.makine_yukleri(genler)
        en_buyuk = yukler[0]
        for y in yukler:
            if y > en_buyuk:
                en_buyuk = y
        return en_buyuk


uygunluk = UygunlukFonksiyonu()


# kromozom: 18 gen var, her gen o işin hangi makineye atandığını tutuyor (1, 2 veya 3)
# her iş zaten tek makineye gittiği için geçersiz kromozom çıkmıyor, ceza gerekmedi
class Kromozom:

    def __init__(self, genler):
        self.genler = genler
        self.uygunluk = uygunluk.hesapla(genler)


# başlangıç popülasyonu: her işe rastgele bir makine vererek kromozomları oluşturuyoruz
class BaslangicPopulasyonu:

    def olustur(self, boyut):
        populasyon = []
        for k in range(boyut):
            genler = []
            for i in range(is_sayisi):
                genler.append(random.randint(1, makine_sayisi))
            populasyon.append(Kromozom(genler))
        return populasyon


# seçim: turnuva seçimi, rastgele k tane kromozom çekip cmax'ı en küçük olanı ebeveyn yapıyoruz
class Secim:

    def __init__(self, k):
        self.k = k
        self.son_adaylar = []

    def turnuva(self, populasyon):
        adaylar = []
        for t in range(self.k):
            sira = random.randint(0, len(populasyon) - 1)
            adaylar.append(populasyon[sira])
        self.son_adaylar = adaylar

        kazanan = adaylar[0]
        for aday in adaylar:
            if aday.uygunluk < kazanan.uygunluk:
                kazanan = aday
        return kazanan


# çaprazlama: tek noktalı, rastgele bir yerden kesip ebeveynlerin parçalarını değiştiriyoruz
# çaprazlama olmazsa çocuklar ebeveynlerin aynısı oluyor
class Caprazlama:

    def __init__(self, oran):
        self.oran = oran

    def kes_birlestir(self, genler1, genler2, nokta):
        cocuk1 = genler1[:nokta] + genler2[nokta:]
        cocuk2 = genler2[:nokta] + genler1[nokta:]
        return cocuk1, cocuk2

    def caprazla(self, ebeveyn1, ebeveyn2):
        if random.random() < self.oran:
            nokta = random.randint(1, is_sayisi - 1)
            return self.kes_birlestir(ebeveyn1.genler, ebeveyn2.genler, nokta)
        else:
            return ebeveyn1.genler[:], ebeveyn2.genler[:]


# mutasyon: her gen "oran" olasılıkla değişiyor, yani o iş başka bir makineye taşınıyor
class Mutasyon:

    def __init__(self, oran):
        self.oran = oran

    def gen_degistir(self, genler, i):
        eski = genler[i]
        yeni = eski
        while yeni == eski:
            yeni = random.randint(1, makine_sayisi)
        genler[i] = yeni

    def mutasyon_uygula(self, genler):
        yeni_genler = genler[:]
        for i in range(is_sayisi):
            if random.random() < self.oran:
                self.gen_degistir(yeni_genler, i)
        return yeni_genler


# genetik algoritma: yukarıdaki sınıfları kullanıyor, en iyi kromozomu bir sonraki nesle
# aynen aktarıyoruz (elitizm), 100 nesil bitince duruyor
class GenetikAlgoritma:

    def __init__(self, pop_boyutu, nesil, cap_orani, mut_orani, k, tohum):
        self.pop_boyutu = pop_boyutu
        self.nesil = nesil
        self.secim = Secim(k)
        self.caprazlama = Caprazlama(cap_orani)
        self.mutasyon = Mutasyon(mut_orani)
        self.tohum = tohum
        self.en_iyi_gecmis = []
        self.ortalama_gecmis = []
        self.en_iyi = None

    def en_iyiyi_bul(self, populasyon):
        en_iyi = populasyon[0]
        for k in populasyon:
            if k.uygunluk < en_iyi.uygunluk:
                en_iyi = k
        return en_iyi

    def ortalama(self, populasyon):
        toplam = 0
        for k in populasyon:
            toplam = toplam + k.uygunluk
        return toplam / len(populasyon)

    def kaydet(self, populasyon):
        self.en_iyi = self.en_iyiyi_bul(populasyon)
        self.en_iyi_gecmis.append(self.en_iyi.uygunluk)
        self.ortalama_gecmis.append(self.ortalama(populasyon))

    def calistir(self):
        random.seed(self.tohum)
        populasyon = BaslangicPopulasyonu().olustur(self.pop_boyutu)
        self.kaydet(populasyon)

        for n in range(self.nesil):
            yeni_populasyon = []
            yeni_populasyon.append(Kromozom(self.en_iyi.genler[:]))

            while len(yeni_populasyon) < self.pop_boyutu:
                ebeveyn1 = self.secim.turnuva(populasyon)
                ebeveyn2 = self.secim.turnuva(populasyon)
                cocuk1, cocuk2 = self.caprazlama.caprazla(ebeveyn1, ebeveyn2)
                cocuk1 = self.mutasyon.mutasyon_uygula(cocuk1)
                cocuk2 = self.mutasyon.mutasyon_uygula(cocuk2)
                yeni_populasyon.append(Kromozom(cocuk1))
                if len(yeni_populasyon) < self.pop_boyutu:
                    yeni_populasyon.append(Kromozom(cocuk2))

            populasyon = yeni_populasyon
            self.kaydet(populasyon)

        return self.en_iyi

    def bulundugu_nesil(self):
        son = self.en_iyi_gecmis[-1]
        for n in range(len(self.en_iyi_gecmis)):
            if self.en_iyi_gecmis[n] == son:
                return n
        return -1


# karşılaştırma yöntemi: işleri sırayla o an en az yüklü makineye veriyoruz
def en_az_yuklu_makineye_ata():
    yukler = []
    for m in range(makine_sayisi):
        yukler.append(0)
    genler = []
    for i in range(is_sayisi):
        en_az = 0
        for m in range(1, makine_sayisi):
            if yukler[m] < yukler[en_az]:
                en_az = m
        yukler[en_az] = yukler[en_az] + is_sureleri[i]
        genler.append(en_az + 1)
    return Kromozom(genler)


def genleri_yaz(genler, nokta=-1):
    yazi = ""
    for i in range(len(genler)):
        if i == nokta:
            yazi = yazi + "| "
        yazi = yazi + str(genler[i]) + " "
    return "[ " + yazi + "]"


def makine_tablosu(kromozom):
    yukler = uygunluk.makine_yukleri(kromozom.genler)
    for m in range(1, makine_sayisi + 1):
        isler = []
        for i in range(is_sayisi):
            if kromozom.genler[i] == m:
                isler.append(i + 1)
        print(f"   Makine {m}: yük = {yukler[m - 1]:3d} dk   işler = {isler}")


def kisit_kontrol(kromozom):
    if len(kromozom.genler) != is_sayisi:
        return False
    for g in kromozom.genler:
        if g < 1 or g > makine_sayisi:
            return False
    return True


# grafikleri kütüphane kullanmadan konsola karakterlerle çiziyoruz
def uygunluk_egrisi_ciz(en_iyi_gecmis, ortalama_gecmis, referans_cmax):
    print("\nUYGUNLUK EĞRİSİ   * = en iyi Cmax    o = popülasyon ortalaması")
    print("                  - = basit yöntem   . = alt sınır")

    ust = referans_cmax
    for d in ortalama_gecmis:
        if d > ust:
            ust = d
    ust = int(ust) + 1
    alt = alt_sinir
    adim = 1
    while (ust - alt) / adim > 20:
        adim = adim + 1
    atla = 2

    deger = ust
    while deger >= alt:
        satir = ""
        for n in range(0, len(en_iyi_gecmis), atla):
            if deger - adim < en_iyi_gecmis[n] <= deger:
                satir = satir + "*"
            elif deger - adim < ortalama_gecmis[n] <= deger:
                satir = satir + "o"
            elif deger - adim < referans_cmax <= deger:
                satir = satir + "-"
            elif deger - adim < alt_sinir <= deger:
                satir = satir + "."
            else:
                satir = satir + " "
        print(f"{deger:5d} |" + satir)
        deger = deger - adim

    sutun_sayisi = (len(en_iyi_gecmis) + atla - 1) // atla
    print("      +" + "-" * sutun_sayisi)
    etiket = ""
    for c in range(0, sutun_sayisi, 5):
        yazi = str(c * atla)
        etiket = etiket + yazi + " " * (5 - len(yazi))
    print("       " + etiket + " (nesil)")


def makine_yuk_grafigi(ga_kromozom, ref_kromozom):
    print("\nMAKİNE YÜKLERİ KARŞILAŞTIRMASI   (her # = 2 dk)")
    ga_yuk = uygunluk.makine_yukleri(ga_kromozom.genler)
    ref_yuk = uygunluk.makine_yukleri(ref_kromozom.genler)
    for m in range(makine_sayisi):
        print(f" Makine {m + 1}  Basit yöntem |" + "#" * (ref_yuk[m] // 2) + f" {ref_yuk[m]} dk")
        print(f"           Genetik alg. |" + "#" * (ga_yuk[m] // 2) + f" {ga_yuk[m]} dk")
        print()


def zaman_cizelgesi_ciz(kromozom, baslik):
    print("\n" + baslik + f"   (Cmax = {kromozom.uygunluk} dk, 1 karakter = 1 dk)")
    for m in range(1, makine_sayisi + 1):
        satir = ""
        for i in range(is_sayisi):
            if kromozom.genler[i] == m:
                etiket = str(i + 1)
                d = is_sureleri[i]
                satir = satir + "[" + etiket + "=" * (d - len(etiket) - 2) + "]"
        print(f"M{m} |" + satir + f"  -> {len(satir)} dk")

    cetvel = ""
    eksen = ""
    for t in range(0, kromozom.uygunluk + 1):
        if t % 10 == 0:
            cetvel = cetvel + "+"
        else:
            cetvel = cetvel + "-"
    for t in range(0, kromozom.uygunluk + 1, 10):
        yazi = str(t)
        eksen = eksen + yazi + " " * (10 - len(yazi))
    print("    " + cetvel)
    print("    " + eksen + "(dk)")


# excelde grafik çizmek istersek diye eğriyi dosyaya da yazıyoruz
def csv_yaz(ga, dosya_adi):
    dosya = open(dosya_adi, "w", encoding="utf-8")
    dosya.write("Nesil;En iyi Cmax;Ortalama Cmax\n")
    for n in range(len(ga.en_iyi_gecmis)):
        ort = str(round(ga.ortalama_gecmis[n], 2)).replace(".", ",")
        dosya.write(str(n) + ";" + str(ga.en_iyi_gecmis[n]) + ";" + ort + "\n")
    dosya.close()


def aday_yaz(adaylar, pop):
    yazi = ""
    for a in adaylar:
        yazi = yazi + "K" + str(pop.index(a) + 1) + "(Cmax=" + str(a.uygunluk) + ") "
    return yazi


# raporda istenen örnek adımlar: 6 kromozomluk küçük bir popülasyonda seçim, çaprazlama, mutasyon
def ornek_adimlar():
    print("\n" + "=" * 70)
    print("ÖRNEK ADIMLAR: seçim, çaprazlama ve mutasyon (6 kromozomluk küçük popülasyon)")
    print("=" * 70)
    random.seed(10)
    mini_pop = BaslangicPopulasyonu().olustur(6)
    for i in range(len(mini_pop)):
        k = mini_pop[i]
        print(f"K{i + 1}: {genleri_yaz(k.genler)} yükler={uygunluk.makine_yukleri(k.genler)} Cmax={k.uygunluk}")

    print("\n[1] SEÇİM - Turnuva (k = 3)")
    secim = Secim(3)
    ebeveyn1 = secim.turnuva(mini_pop)
    print("   1. turnuva adayları: " + aday_yaz(secim.son_adaylar, mini_pop)
          + "-> kazanan K" + str(mini_pop.index(ebeveyn1) + 1))
    ebeveyn2 = secim.turnuva(mini_pop)
    print("   2. turnuva adayları: " + aday_yaz(secim.son_adaylar, mini_pop)
          + "-> kazanan K" + str(mini_pop.index(ebeveyn2) + 1))
    while ebeveyn2 is ebeveyn1:
        ebeveyn2 = secim.turnuva(mini_pop)
        print("   (aynı birey çıktı, tekrar) adaylar: " + aday_yaz(secim.son_adaylar, mini_pop)
              + "-> kazanan K" + str(mini_pop.index(ebeveyn2) + 1))

    nokta = 6
    print(f"\n[2] ÇAPRAZLAMA - Tek noktalı, kesim noktası = {nokta} (ilk {nokta} gen | kalan {is_sayisi - nokta} gen)")
    capraz = Caprazlama(1.0)
    cocuk1, cocuk2 = capraz.kes_birlestir(ebeveyn1.genler, ebeveyn2.genler, nokta)
    print("   Ebeveyn 1: " + genleri_yaz(ebeveyn1.genler, nokta) + f" Cmax={ebeveyn1.uygunluk}")
    print("   Ebeveyn 2: " + genleri_yaz(ebeveyn2.genler, nokta) + f" Cmax={ebeveyn2.uygunluk}")
    print("   Çocuk 1  : " + genleri_yaz(cocuk1, nokta) + f" Cmax={uygunluk.hesapla(cocuk1)}")
    print("   Çocuk 2  : " + genleri_yaz(cocuk2, nokta) + f" Cmax={uygunluk.hesapla(cocuk2)}")

    gen_no = 2
    mut = Mutasyon(1.0)
    mutasyonlu = cocuk1[:]
    mut.gen_degistir(mutasyonlu, gen_no)
    print(f"\n[3] MUTASYON - Çocuk 1'in {gen_no + 1}. geni (İş {gen_no + 1}) başka makineye taşınıyor")
    print(f"   İş {gen_no + 1}: Makine {cocuk1[gen_no]} -> Makine {mutasyonlu[gen_no]}")
    print("   Önce : " + genleri_yaz(cocuk1) + f" yükler={uygunluk.makine_yukleri(cocuk1)} Cmax={uygunluk.hesapla(cocuk1)}")
    print("   Sonra: " + genleri_yaz(mutasyonlu) + f" yükler={uygunluk.makine_yukleri(mutasyonlu)} Cmax={uygunluk.hesapla(mutasyonlu)}")


def deney(p_boyut, m_orani):
    kosumlar = []
    for t in tohumlar:
        ga = GenetikAlgoritma(p_boyut, nesil_sayisi, caprazlama_orani, m_orani, turnuva_k, t)
        ga.calistir()
        kosumlar.append(ga)
    return kosumlar


def deney_satiri_yaz(etiket, kosumlar):
    degerler = []
    nesiller = []
    for ga in kosumlar:
        degerler.append(ga.en_iyi.uygunluk)
        nesiller.append(ga.bulundugu_nesil())
    toplam = 0
    for d in degerler:
        toplam = toplam + d
    ort = toplam / len(degerler)
    toplam_n = 0
    for n in nesiller:
        toplam_n = toplam_n + n
    ort_n = toplam_n / len(nesiller)
    alt_sinira_ulasan = 0
    for d in degerler:
        if d == alt_sinir:
            alt_sinira_ulasan = alt_sinira_ulasan + 1

    satir = f"{etiket:>12} |"
    for d in degerler:
        satir = satir + f"{d:5d}"
    ulasan_yazi = str(alt_sinira_ulasan) + "/" + str(len(degerler))
    satir = satir + f" | {ort:6.1f} {min(degerler):6d} {max(degerler):7d} | {ulasan_yazi:>9} | {ort_n:10.1f}"
    print(satir)


def tablo_basligi(ilk_sutun):
    baslik = f"{ilk_sutun:>12} |"
    for t in tohumlar:
        baslik = baslik + f"   T{t}"
    baslik = baslik + f" | {'Ort.':>6} {'En iyi':>6} {'En kötü':>7} | Alt sınır | Ort. nesil"
    print(baslik)
    print("-" * len(baslik))


# ana program
print("=" * 70)
print("PROJE 5 - İŞLERİN MAKİNELERE ATANMASI (GENETİK ALGORİTMA)")
print("=" * 70)
print("İş no :", end="")
for i in range(is_sayisi):
    print(f"{i + 1:4d}", end="")
print()
print("Süre  :", end="")
for s in is_sureleri:
    print(f"{s:4d}", end="")
print()
print(f"İş sayısı = {is_sayisi}, makine sayısı = {makine_sayisi}, toplam süre = {toplam_sure} dk")
print(f"Alt sınır = max( {toplam_sure}/{makine_sayisi} yukarı yuvarlanmış , en uzun iş {en_uzun_is} ) = {alt_sinir} dk")
print(f"Parametreler: popülasyon={pop_boyutu}, nesil={nesil_sayisi}, çaprazlama={caprazlama_orani}, "
      f"mutasyon={mutasyon_orani} (gen başına), turnuva k={turnuva_k}, elitizm=1")

ornek_adimlar()

referans = en_az_yuklu_makineye_ata()
print("\n" + "=" * 70)
print("REFERANS YÖNTEM: her iş sırayla o anda en az yüklü makineye")
print("=" * 70)
print("Kromozom: " + genleri_yaz(referans.genler) + f" Cmax={referans.uygunluk}")
makine_tablosu(referans)

print("\n" + "=" * 70)
print(f"DENEY 1: Mutasyon oranının etkisi (popülasyon={pop_boyutu}, {len(tohumlar)} farklı tohum, değerler Cmax)")
print("=" * 70)
tablo_basligi("Mutasyon")
tum_kosumlar = []
for oran in mutasyon_oranlari:
    kosumlar = deney(pop_boyutu, oran)
    deney_satiri_yaz(f"%{int(oran * 100)}", kosumlar)
    for ga in kosumlar:
        tum_kosumlar.append(ga)

print("\n" + "=" * 70)
print(f"DENEY 2: Popülasyon boyutunun etkisi (mutasyon=%{int(mutasyon_orani * 100)}, değerler Cmax)")
print("=" * 70)
tablo_basligi("Popülasyon")
for boyut in pop_boyutlari:
    kosumlar = deney(boyut, mutasyon_orani)
    deney_satiri_yaz(str(boyut), kosumlar)

# en iyi koşumu seçiyoruz, eşitlik olursa daha erken bulan
en_iyi_ga = tum_kosumlar[0]
for ga in tum_kosumlar:
    if ga.en_iyi.uygunluk < en_iyi_ga.en_iyi.uygunluk:
        en_iyi_ga = ga
    elif ga.en_iyi.uygunluk == en_iyi_ga.en_iyi.uygunluk and ga.bulundugu_nesil() < en_iyi_ga.bulundugu_nesil():
        en_iyi_ga = ga
en_iyi = en_iyi_ga.en_iyi

print("\n" + "=" * 70)
print("EN İYİ ÇÖZÜM")
print("=" * 70)
print(f"Tohum = {en_iyi_ga.tohum}, mutasyon oranı = %{int(en_iyi_ga.mutasyon.oran * 100)}, "
      f"bulunduğu nesil = {en_iyi_ga.bulundugu_nesil()}")
print("Kromozom: " + genleri_yaz(en_iyi.genler) + f" Cmax={en_iyi.uygunluk}")
makine_tablosu(en_iyi)

uygunluk_egrisi_ciz(en_iyi_ga.en_iyi_gecmis, en_iyi_ga.ortalama_gecmis, referans.uygunluk)
makine_yuk_grafigi(en_iyi, referans)
zaman_cizelgesi_ciz(referans, "ZAMAN ÇİZELGESİ - Basit yöntem")
zaman_cizelgesi_ciz(en_iyi, "ZAMAN ÇİZELGESİ - Genetik algoritma")
csv_yaz(en_iyi_ga, "uygunluk_egrisi.csv")
print("\nUygunluk eğrisi verisi 'uygunluk_egrisi.csv' dosyasına yazıldı.")

print("\n" + "=" * 70)
print("DEĞERLENDİRME")
print("=" * 70)
ga_yuk = uygunluk.makine_yukleri(en_iyi.genler)
ref_yuk = uygunluk.makine_yukleri(referans.genler)
kazanc = referans.uygunluk - en_iyi.uygunluk
print(f"Basit yöntem Cmax = {referans.uygunluk} dk, genetik algoritma Cmax = {en_iyi.uygunluk} dk")
print(f"Kazanç = {kazanc} dk (%{100 * kazanc / referans.uygunluk:.1f} daha kısa)")
print(f"Toplam süre iki yöntemde de aynı: {sum(ref_yuk)} dk ve {sum(ga_yuk)} dk")
print(f"En yüklü - en az yüklü makine farkı: basit yöntemde {max(ref_yuk) - min(ref_yuk)} dk, "
      f"GA'da {max(ga_yuk) - min(ga_yuk)} dk")
if en_iyi.uygunluk == alt_sinir:
    print(f"GA sonucu alt sınıra ({alt_sinir} dk) eşit, yani bu veri için en iyi (optimal) çözüm bulundu.")
else:
    print(f"GA sonucu alt sınırdan {en_iyi.uygunluk - alt_sinir} dk uzakta.")
if kisit_kontrol(en_iyi):
    print("Kısıt kontrolü: her iş tam olarak bir makineye atanmış, çözüm geçerli.")
else:
    print("Kısıt kontrolü: HATA, geçersiz çözüm!")
