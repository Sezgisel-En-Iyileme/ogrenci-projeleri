import random
import statistics
import matplotlib.pyplot as plt


# =============================================================================
# 1. VERİ SETİ (25 Kamp Eşyası, Kapasite = 38 kg)
# =============================================================================
ESYALAR = [
    {"no": 1,  "ad": "Çadır (Hafif)",           "agirlik": 7, "deger": 42},
    {"no": 2,  "ad": "Uyku Tulumu",             "agirlik": 5, "deger": 32},
    {"no": 3,  "ad": "Su Matarası (Dolu)",      "agirlik": 2, "deger": 24},
    {"no": 4,  "ad": "Kamp Matı",               "agirlik": 3, "deger": 14},
    {"no": 5,  "ad": "İlk Yardım Çantası",      "agirlik": 2, "deger": 22},
    {"no": 6,  "ad": "Kamp Ocağı + Kartuş",     "agirlik": 4, "deger": 22},
    {"no": 7,  "ad": "Konserve Yemek Seti",     "agirlik": 5, "deger": 26},
    {"no": 8,  "ad": "Enerji Barları (Paket)",  "agirlik": 2, "deger": 15},
    {"no": 9,  "ad": "Su Filtresi",             "agirlik": 1, "deger": 6},
    {"no": 10, "ad": "Tencere / Kupa Seti",     "agirlik": 3, "deger": 13},
    {"no": 11, "ad": "Yağmurluk",               "agirlik": 2, "deger": 13},
    {"no": 12, "ad": "Polar Ceket",             "agirlik": 3, "deger": 15},
    {"no": 13, "ad": "Termal İçlik",            "agirlik": 2, "deger": 12},
    {"no": 14, "ad": "Yedek Ayakkabı",          "agirlik": 4, "deger": 18},
    {"no": 15, "ad": "Kafa Lambası",            "agirlik": 1, "deger": 8},
    {"no": 16, "ad": "Powerbank",               "agirlik": 2, "deger": 14},
    {"no": 17, "ad": "GPS / Pusula",            "agirlik": 1, "deger": 10},
    {"no": 18, "ad": "Çakı / Çok Amaçlı Alet",  "agirlik": 1, "deger": 9},
    {"no": 19, "ad": "Halat (15m)",             "agirlik": 4, "deger": 16},
    {"no": 20, "ad": "Balta (Küçük)",           "agirlik": 5, "deger": 16},
    {"no": 21, "ad": "Güneş Paneli (Katlanır)", "agirlik": 5, "deger": 19},
    {"no": 22, "ad": "Fotoğraf Makinesi",       "agirlik": 6, "deger": 22},
    {"no": 23, "ad": "Kamp Sandalyesi",         "agirlik": 7, "deger": 24},
    {"no": 24, "ad": "Hamak",                   "agirlik": 4, "deger": 12},
    {"no": 25, "ad": "Taşınabilir Hoparlör",    "agirlik": 3, "deger": 8},
]

KAPASITE = 38


# =============================================================================
# 2. GENETİK ALGORİTMA SINIFLARI (Hazır Kütüphane Kullanılmadan)
# =============================================================================
class Kromozom:
    """
    Sırt çantası probleminde tek bir aday çözümü temsil eder.
    genler: 0 ve 1'lerden oluşan, eşya sayısı uzunluğunda ikili liste.
    """
    def __init__(self, genler):
        self.genler = list(genler)
        self.toplam_agirlik = 0
        self.toplam_deger = 0
        self.uygunluk = 0.0
        self.gecerli_mi = True

    def kopyala(self):
        yeni = Kromozom(self.genler)
        yeni.toplam_agirlik = self.toplam_agirlik
        yeni.toplam_deger = self.toplam_deger
        yeni.uygunluk = self.uygunluk
        yeni.gecerli_mi = self.gecerli_mi
        return yeni


class BaslangicPopulasyonu:
    """
    Belirtilen popülasyon boyutunda rastgele ikili kromozomlar üretir.
    """
    def __init__(self, populasyon_boyutu, gen_sayisi):
        self.populasyon_boyutu = populasyon_boyutu
        self.gen_sayisi = gen_sayisi

    def olustur(self):
        populasyon = []
        for _ in range(self.populasyon_boyutu):
            genler = [random.randint(0, 1) for _ in range(self.gen_sayisi)]
            populasyon.append(Kromozom(genler))
        return populasyon


class UygunlukFonksiyonu:
    """
    Kromozomun toplam ağırlık ve değerini hesaplar.
    Kapasite aşımında doğrusal ceza yöntemi uygular:
        f(x) = max(0, Toplam_Deger - ceza_katsayisi * max(0, Toplam_Agirlik - Kapasite))
    """
    def __init__(self, esyalar, kapasite, ceza_katsayisi=20.0):
        self.esyalar = esyalar
        self.kapasite = kapasite
        self.ceza_katsayisi = ceza_katsayisi

    def degerlendir(self, kromozom):
        agirlik = 0
        deger = 0
        for gen, esya in zip(kromozom.genler, self.esyalar):
            if gen == 1:
                agirlik += esya["agirlik"]
                deger += esya["deger"]

        asim = max(0, agirlik - self.kapasite)
        ceza = self.ceza_katsayisi * asim

        kromozom.toplam_agirlik = agirlik
        kromozom.toplam_deger = deger
        kromozom.gecerli_mi = (asim == 0)
        kromozom.uygunluk = max(0.0, deger - ceza)
        return kromozom.uygunluk


class Secim:
    """
    Yeni nesil için ebeveyn seçimi yapar.
    Desteklenen yöntemler: 'turnuva' ve 'rulet'.
    """
    def __init__(self, yontem="turnuva", turnuva_boyutu=3):
        self.yontem = yontem
        self.turnuva_boyutu = turnuva_boyutu

    def ebeveyn_sec(self, populasyon):
        if self.yontem == "turnuva":
            return self._turnuva_secimi(populasyon)
        elif self.yontem == "rulet":
            return self._rulet_secimi(populasyon)
        else:
            raise ValueError(f"Bilinmeyen seçim yöntemi: {self.yontem}")

    def _turnuva_secimi(self, populasyon):
        adaylar = random.sample(populasyon, self.turnuva_boyutu)
        return max(adaylar, key=lambda k: k.uygunluk).kopyala()

    def _rulet_secimi(self, populasyon):
        toplam_uygunluk = sum(k.uygunluk for k in populasyon)
        if toplam_uygunluk == 0:
            return random.choice(populasyon).kopyala()

        esik = random.uniform(0, toplam_uygunluk)
        kumulatif = 0.0
        for birey in populasyon:
            kumulatif += birey.uygunluk
            if kumulatif >= esik:
                return birey.kopyala()
        return populasyon[-1].kopyala()


class Caprazlama:
    """
    İki ebeveyn arasında Tek Noktalı Çaprazlama uygular.
    """
    def __init__(self, caprazlama_orani=0.80):
        self.caprazlama_orani = caprazlama_orani

    def uygula(self, ebeveyn1, ebeveyn2):
        if random.random() < self.caprazlama_orani:
            kesim = random.randint(1, len(ebeveyn1.genler) - 1)
            cocuk1_gen = ebeveyn1.genler[:kesim] + ebeveyn2.genler[kesim:]
            cocuk2_gen = ebeveyn2.genler[:kesim] + ebeveyn1.genler[kesim:]
            return Kromozom(cocuk1_gen), Kromozom(cocuk2_gen)
        return ebeveyn1.kopyala(), ebeveyn2.kopyala()


class Mutasyon:
    """
    Kromozomun her genine bağımsız olarak Bit-Flip (0 <-> 1) mutasyonu uygular.
    """
    def __init__(self, mutasyon_orani=0.04):
        self.mutasyon_orani = mutasyon_orani

    def uygula(self, kromozom):
        for i in range(len(kromozom.genler)):
            if random.random() < self.mutasyon_orani:
                kromozom.genler[i] = 1 - kromozom.genler[i]
        return kromozom


class GenetikAlgoritma:
    """
    Tüm sınıfları bir araya getirerek genetik algoritma döngüsünü yürütür.
    """
    def __init__(
        self,
        esyalar,
        kapasite,
        populasyon_boyutu=60,
        nesil_sayisi=150,
        caprazlama_orani=0.80,
        mutasyon_orani=0.04,
        secim_yontemi="turnuva",
        turnuva_boyutu=3,
        ceza_katsayisi=20.0,
        elitizm_sayisi=2,
        seed=42,
    ):
        self.esyalar = esyalar
        self.kapasite = kapasite
        self.populasyon_boyutu = populasyon_boyutu
        self.nesil_sayisi = nesil_sayisi
        self.elitizm_sayisi = elitizm_sayisi
        self.seed = seed

        self.baslangic = BaslangicPopulasyonu(populasyon_boyutu, len(esyalar))
        self.uygunluk_fonk = UygunlukFonksiyonu(esyalar, kapasite, ceza_katsayisi)
        self.secim = Secim(secim_yontemi, turnuva_boyutu)
        self.caprazlama = Caprazlama(caprazlama_orani)
        self.mutasyon = Mutasyon(mutasyon_orani)

    def calistir(self):
        random.seed(self.seed)
        populasyon = self.baslangic.olustur()
        for birey in populasyon:
            self.uygunluk_fonk.degerlendir(birey)

        en_iyi_gecmis = []
        ortalama_gecmis = []
        genel_en_iyi = max(populasyon, key=lambda k: k.uygunluk).kopyala()
        yakinsama_nesli = 0

        for nesil in range(1, self.nesil_sayisi + 1):
            populasyon.sort(key=lambda k: k.uygunluk, reverse=True)

            if populasyon[0].uygunluk > genel_en_iyi.uygunluk:
                genel_en_iyi = populasyon[0].kopyala()
                yakinsama_nesli = nesil

            en_iyi_gecmis.append(populasyon[0].uygunluk)
            ortalama_gecmis.append(
                sum(k.uygunluk for k in populasyon) / len(populasyon)
            )

            # Elitizm: en iyi bireyleri doğrudan yeni nesle aktar
            yeni_populasyon = [
                populasyon[i].kopyala() for i in range(self.elitizm_sayisi)
            ]

            while len(yeni_populasyon) < self.populasyon_boyutu:
                e1 = self.secim.ebeveyn_sec(populasyon)
                e2 = self.secim.ebeveyn_sec(populasyon)
                c1, c2 = self.caprazlama.uygula(e1, e2)
                c1 = self.mutasyon.uygula(c1)
                c2 = self.mutasyon.uygula(c2)
                self.uygunluk_fonk.degerlendir(c1)
                self.uygunluk_fonk.degerlendir(c2)

                yeni_populasyon.append(c1)
                if len(yeni_populasyon) < self.populasyon_boyutu:
                    yeni_populasyon.append(c2)

            populasyon = yeni_populasyon

        return {
            "en_iyi": genel_en_iyi,
            "en_iyi_gecmis": en_iyi_gecmis,
            "ortalama_gecmis": ortalama_gecmis,
            "yakinsama_nesli": yakinsama_nesli,
        }


# =============================================================================
# 3. REFERANS YÖNTEMLER (Açgözlü Algoritma & Dinamik Programlama)
# =============================================================================
def acgozlu_cozum(esyalar, kapasite):
    """Değer / Ağırlık oranına göre azalan sırada eşya seçer."""
    sirali = sorted(esyalar, key=lambda e: e["deger"] / e["agirlik"], reverse=True)
    toplam_agirlik = 0
    toplam_deger = 0
    secilenler = []

    for esya in sirali:
        if toplam_agirlik + esya["agirlik"] <= kapasite:
            toplam_agirlik += esya["agirlik"]
            toplam_deger += esya["deger"]
            secilenler.append(esya["no"])

    return toplam_deger, toplam_agirlik, sorted(secilenler)


def dinamik_programlama_cozum(esyalar, kapasite):
    """0/1 Sırt Çantası problemi için kesin (garantili) optimum çözümü bulur."""
    n = len(esyalar)
    dp = [[0] * (kapasite + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w = esyalar[i - 1]["agirlik"]
        v = esyalar[i - 1]["deger"]
        for c in range(kapasite + 1):
            if w <= c:
                dp[i][c] = max(dp[i - 1][c], dp[i - 1][c - w] + v)
            else:
                dp[i][c] = dp[i - 1][c]

    secilenler = []
    c = kapasite
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            secilenler.append(esyalar[i - 1]["no"])
            c -= esyalar[i - 1]["agirlik"]

    toplam_agirlik = sum(e["agirlik"] for e in esyalar if e["no"] in secilenler)
    return dp[n][kapasite], toplam_agirlik, sorted(secilenler)


# =============================================================================
# 4. DENEYLER VE GÖRSELLEŞTİRME
# =============================================================================
def grafikleri_ciz(ana_sonuc, acgozlu_deger, dp_deger, ceza_sonuclari, secim_sonuclari, mut_sonuclari):
    # --- Grafik 1: Uygunluk Eğrisi ---
    plt.figure(figsize=(9, 5))
    nesiller = range(1, len(ana_sonuc["en_iyi_gecmis"]) + 1)
    plt.plot(nesiller, ana_sonuc["en_iyi_gecmis"], label="GA En İyi Uygunluk", linewidth=2, color="#1f77b4")
    plt.plot(nesiller, ana_sonuc["ortalama_gecmis"], label="GA Ortalama Uygunluk", linewidth=1.5, linestyle="--", color="#ff7f0e")
    plt.axhline(acgozlu_deger, color="gray", linestyle=":", linewidth=1.5, label=f"Açgözlü Referans ({acgozlu_deger})")
    plt.axhline(dp_deger, color="green", linestyle="-.", linewidth=1.5, label=f"Kesin Optimum - DP ({dp_deger})")
    plt.title("Nesillere Göre Uygunluk Değişimi (Seed = 42)")
    plt.xlabel("Nesil")
    plt.ylabel("Uygunluk Değeri")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("uygunluk_egrisi.png", dpi=200)
    plt.close()

    # --- Grafik 2: En İyi Çözümün Görselleştirilmesi ---
    en_iyi = ana_sonuc["en_iyi"]
    secilen_esyalar = [e for g, e in zip(en_iyi.genler, ESYALAR) if g == 1]
    adlar = [f"{e['no']}. {e['ad']}" for e in secilen_esyalar]
    degerler = [e["deger"] for e in secilen_esyalar]
    agirliklar = [e["agirlik"] for e in secilen_esyalar]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.5))
    ax1.barh(adlar, degerler, color="#2ca02c")
    ax1.set_title(f"Seçilen Eşyaların Değerleri (Toplam = {en_iyi.toplam_deger})")
    ax1.set_xlabel("Değer (Puan)")
    ax1.invert_yaxis()
    ax1.grid(axis="x", alpha=0.3)

    ax2.barh(adlar, agirliklar, color="#1f77b4")
    ax2.set_title(f"Seçilen Eşyaların Ağırlıkları (Toplam = {en_iyi.toplam_agirlik}/{KAPASITE} kg)")
    ax2.set_xlabel("Ağırlık (kg)")
    ax2.invert_yaxis()
    ax2.grid(axis="x", alpha=0.3)

    plt.tight_layout()
    plt.savefig("en_iyi_cozum.png", dpi=200)
    plt.close()

    # --- Grafik 3: Deney Karşılaştırmaları ---
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))

    # Ceza Katsayısı
    ceza_etiket = [f"λ={k}" for k in ceza_sonuclari.keys()]
    ceza_agirlik = [v["agirlik"] for v in ceza_sonuclari.values()]
    axes[0].bar(ceza_etiket, ceza_agirlik, color=["#d62728", "#2ca02c", "#9467bd"])
    axes[0].axhline(KAPASITE, color="black", linestyle="--", label=f"Kapasite ({KAPASITE} kg)")
    axes[0].set_title("Ceza Katsayısının Ağırlığa Etkisi")
    axes[0].set_ylabel("Bulunan Çözüm Ağırlığı (kg)")
    axes[0].legend()

    # Seçim Yöntemi
    secim_etiket = list(secim_sonuclari.keys())
    secim_ort = [v["ort_uygunluk"] for v in secim_sonuclari.values()]
    axes[1].bar(secim_etiket, secim_ort, color=["#1f77b4", "#ff7f0e"])
    axes[1].set_ylim(min(secim_ort) - 10, dp_deger + 5)
    axes[1].axhline(dp_deger, color="green", linestyle="--", label=f"Optimum ({dp_deger})")
    axes[1].set_title("Seçim Yöntemi (5 Koşum Ort.)")
    axes[1].set_ylabel("Ortalama Uygunluk")
    axes[1].legend()

    # Mutasyon Oranı
    mut_etiket = [f"pm={m}" for m in mut_sonuclari.keys()]
    mut_ort = [v["ort_uygunluk"] for v in mut_sonuclari.values()]
    axes[2].bar(mut_etiket, mut_ort, color=["#8c564b", "#2ca02c", "#e377c2"])
    axes[2].set_ylim(min(mut_ort) - 10, dp_deger + 5)
    axes[2].axhline(dp_deger, color="green", linestyle="--", label=f"Optimum ({dp_deger})")
    axes[2].set_title("Mutasyon Oranı Duyarlılığı")
    axes[2].set_ylabel("Ortalama Uygunluk")
    axes[2].legend()

    plt.tight_layout()
    plt.savefig("deney_karsilastirma.png", dpi=200)
    plt.close()


def main():
    # 1. Referans Yöntemler
    acgozlu_val, acgozlu_w, acgozlu_sec = acgozlu_cozum(ESYALAR, KAPASITE)
    dp_val, dp_w, dp_sec = dinamik_programlama_cozum(ESYALAR, KAPASITE)

    print("=" * 65)
    print("REFERANS YÖNTEM SONUÇLARI")
    print("=" * 65)
    print(f"Açgözlü (Greedy)      : Değer = {acgozlu_val}, Ağırlık = {acgozlu_w}/{KAPASITE} kg, Eşyalar = {acgozlu_sec}")
    print(f"Dinamik Programlama   : Değer = {dp_val}, Ağırlık = {dp_w}/{KAPASITE} kg, Eşyalar = {dp_sec}")

    # 2. Deney 1: 5 Farklı Seed ile Çoklu Koşum
    tohumlar = [42, 100, 2026, 7, 99]
    print("\n" + "=" * 65)
    print("DENEY 1: FARKLI TOHUMLARLA (SEED) ÇOKLU KOŞUM SONUÇLARI")
    print("=" * 65)
    print(f"{'Seed':<8}{'Uygunluk':<12}{'Değer':<10}{'Ağırlık':<12}{'Geçerli?':<12}{'Yakınsama Nesli'}")

    ana_sonuc = None
    kosum_uygunluklari = []
    for s in tohumlar:
        ga = GenetikAlgoritma(ESYALAR, KAPASITE, seed=s)
        sonuc = ga.calistir()
        b = sonuc["en_iyi"]
        kosum_uygunluklari.append(b.uygunluk)
        if s == 42:
            ana_sonuc = sonuc
        print(f"{s:<8}{b.uygunluk:<12.1f}{b.toplam_deger:<10}{b.toplam_agirlik:<12}{str(b.gecerli_mi):<12}{sonuc['yakinsama_nesli']}")

    print(f"Ortalama Uygunluk: {statistics.mean(kosum_uygunluklari):.2f} | Std. Sapma: {statistics.stdev(kosum_uygunluklari):.2f}")

    # En iyi çözümün detayları (Seed=42)
    en_iyi_42 = ana_sonuc["en_iyi"]
    secilen_nolar = [e["no"] for g, e in zip(en_iyi_42.genler, ESYALAR) if g == 1]
    print(f"\nSeed=42 En İyi Kromozom : {en_iyi_42.genler}")
    print(f"Seçilen Eşya Numaraları : {secilen_nolar}")

    # 3. Deney 2: Ceza Katsayısı Analizi
    print("\n" + "=" * 65)
    print("DENEY 2: CEZA KATSAYISI (λ) ETKİSİ (Seed = 42)")
    print("=" * 65)
    ceza_sonuclari = {}
    for lam in [1, 20, 1000]:
        ga = GenetikAlgoritma(ESYALAR, KAPASITE, ceza_katsayisi=lam, seed=42)
        b = ga.calistir()["en_iyi"]
        ceza_sonuclari[lam] = {"uygunluk": b.uygunluk, "deger": b.toplam_deger, "agirlik": b.toplam_agirlik, "gecerli": b.gecerli_mi}
        print(f"λ = {lam:<5} -> Uygunluk: {b.uygunluk:<7.1f} | Değer: {b.toplam_deger:<5} | Ağırlık: {b.toplam_agirlik}/{KAPASITE} kg | Geçerli: {b.gecerli_mi}")

    # 4. Deney 3: Seçim Yöntemi Karşılaştırması
    print("\n" + "=" * 65)
    print("DENEY 3: SEÇİM YÖNTEMİ KARŞILAŞTIRMASI (5 Koşum Ortalaması)")
    print("=" * 65)
    secim_sonuclari = {}
    for yontem in ["turnuva", "rulet"]:
        degerler = []
        for s in tohumlar:
            ga = GenetikAlgoritma(ESYALAR, KAPASITE, secim_yontemi=yontem, seed=s)
            degerler.append(ga.calistir()["en_iyi"].uygunluk)
        secim_sonuclari[yontem] = {"ort_uygunluk": statistics.mean(degerler), "std": statistics.stdev(degerler)}
        print(f"{yontem.capitalize():<10} -> Ort. Uygunluk: {statistics.mean(degerler):.2f} | En İyi: {max(degerler):.1f} | Std: {statistics.stdev(degerler):.2f}")

    # 5. Deney 4: Parametre Duyarlılığı (Mutasyon Oranı ve Popülasyon Boyutu)
    print("\n" + "=" * 65)
    print("DENEY 4: PARAMETRE DUYARLILIĞI (5 Koşum Ortalaması)")
    print("=" * 65)
    mut_sonuclari = {}
    for pm in [0.005, 0.04, 0.20]:
        degerler = [GenetikAlgoritma(ESYALAR, KAPASITE, mutasyon_orani=pm, seed=s).calistir()["en_iyi"].uygunluk for s in tohumlar]
        mut_sonuclari[pm] = {"ort_uygunluk": statistics.mean(degerler)}
        print(f"Mutasyon pm={pm:<6} -> Ort. Uygunluk: {statistics.mean(degerler):.2f} | En İyi: {max(degerler):.1f}")

    for pop in [20, 60, 120]:
        degerler = [GenetikAlgoritma(ESYALAR, KAPASITE, populasyon_boyutu=pop, seed=s).calistir()["en_iyi"].uygunluk for s in tohumlar]
        print(f"Popülasyon N={pop:<5} -> Ort. Uygunluk: {statistics.mean(degerler):.2f} | En İyi: {max(degerler):.1f}")

    # 6. Grafikleri Kaydet
    grafikleri_ciz(ana_sonuc, acgozlu_val, dp_val, ceza_sonuclari, secim_sonuclari, mut_sonuclari)
    print("\nGrafikler kaydedildi: uygunluk_egrisi.png, en_iyi_cozum.png, deney_karsilastirma.png")


if __name__ == "__main__":
    main()