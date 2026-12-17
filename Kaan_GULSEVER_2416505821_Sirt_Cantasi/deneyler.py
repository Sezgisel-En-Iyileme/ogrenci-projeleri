# -*- coding: utf-8 -*-
# Deneyler ve grafikler (matplotlib sadece cizim icin kullanildi)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sirt_cantasi_ga import *

O = OPTIMUM_DEGER
SEEDLER = range(1, 11)

def kosum(**kw):
    r = [genetik_algoritma(seed=s, **kw)[0].toplam_deger() for s in SEEDLER]
    return sum(r) / len(r), max(r), min(r), r.count(O)

satirlar = []
def deney(ad, **kw):
    ort, enb, enk, say = kosum(**kw)
    satirlar.append((ad, ort, enb, enk, say))
    print(f"{ad:32s} ort={ort:,.0f} enb={enb:,} enk={enk:,} opt={say}/10")

deney("Temel (onarim, turnuva)")
deney("Ceza k=1 (onarimsiz)", onarim=False, ceza_katsayisi=1)
deney("Ceza k=10 (onarimsiz)", onarim=False, ceza_katsayisi=10)
deney("Ceza k=1000 (onarimsiz)", onarim=False, ceza_katsayisi=1000)
deney("Rulet secimi", secim_yontemi="rulet")
deney("Mutasyon 0.001", mutasyon_orani=0.001)
deney("Mutasyon 0.05", mutasyon_orani=0.05)
deney("Mutasyon 0.20", mutasyon_orani=0.20)
deney("Populasyon 30", pop_boyutu=30)
deney("Caprazlama 0.5", caprazlama_orani=0.5)

with open("deney_sonuclari.txt", "w", encoding="utf-8") as f:
    for a, o, b, k, s in satirlar:
        f.write(f"{a}\t{o:.0f}\t{b}\t{k}\t{s}\n")

# 1) Uygunluk egrisi
en_iyi, eg, og = genetik_algoritma(seed=9)
plt.figure(figsize=(8, 4.5))
plt.plot(eg, label="En iyi uygunluk", color="#1f6f50", lw=2)
plt.plot(og, label="Ortalama uygunluk", color="#e08a2c", lw=1.5)
plt.axhline(O, ls="--", color="gray", label="Literatür optimumu")
plt.xlabel("Nesil"); plt.ylabel("Uygunluk (toplam değer)")
plt.title("Nesillere göre uygunluk değişimi (seed=9)")
plt.ticklabel_format(style="plain", axis="y")
plt.legend(); plt.grid(alpha=.3); plt.tight_layout()
plt.savefig("uygunluk_egrisi.png", dpi=150); plt.close()

# 2) En iyi cozumun gorsellestirilmesi
renk = ["#1f6f50" if g else "#cccccc" for g in en_iyi.genler]
plt.figure(figsize=(9, 4))
plt.bar(range(1, ESYA_SAYISI + 1), [d / 1000 for d in DEGERLER], color=renk)
plt.xticks(range(1, ESYA_SAYISI + 1))
plt.xlabel("Eşya no"); plt.ylabel("Değer (bin)")
plt.title(f"En iyi çözüm: yeşil = çantaya alınan ({sum(en_iyi.genler)} eşya)  |  "
          f"Ağırlık {en_iyi.toplam_agirlik():,} / {KAPASITE:,}")
plt.tight_layout(); plt.savefig("en_iyi_cozum.png", dpi=150); plt.close()

# 3) Karsilastirma
g = acgozlu_yontem().toplam_deger()
ga_ort = satirlar[0][1]
ad = ["Açgözlü\n(değer/ağırlık)", "GA ortalama\n(10 koşum)", "GA en iyi", "Literatür\noptimumu"]
v = [g, ga_ort, en_iyi.toplam_deger(), O]
plt.figure(figsize=(8, 4.5))
b = plt.bar(ad, v, color=["#e08a2c", "#7fb89d", "#1f6f50", "gray"])
for r, x in zip(b, v):
    plt.text(r.get_x() + r.get_width() / 2, x + 8000, f"{x:,.0f}", ha="center", fontsize=9)
plt.ylim(13_000_000, 13_650_000); plt.ticklabel_format(style="plain", axis="y")
plt.title("Referans yöntemle karşılaştırma"); plt.tight_layout()
plt.savefig("karsilastirma.png", dpi=150); plt.close()

print("GA en iyi (seed 9):", en_iyi.toplam_deger(), "Acgozlu:", g)
