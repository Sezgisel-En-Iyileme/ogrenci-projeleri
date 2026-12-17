# Sırt Çantası Problemi – Genetik Algoritma

**Hazırlayan:** Kaan GÜLSEVER – 2416505821
**Ders:** Sezgisel Eniyileme – Araştırma Görevlisi Dr. Rümeysa ATMACA
**Konu:** 1) Sırt Çantası Problemi

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `sirt_cantasi_ga.py` | Veri seti, GA sınıfları (Kromozom, Populasyon, Uygunluk, Secim, Caprazlama, Mutasyon), GA döngüsü ve açgözlü referans yöntem |
| `deneyler.py` | 10 farklı seed ile parametre deneyleri ve grafikler |
| `Sirt_Cantasi_GA_Rapor.pdf` | Proje raporu |
| `Sirt_Cantasi_GA_Sunum.pdf` | Sunum |

## Çalıştırma

Python 3 gereklidir. Genetik algoritma hazır kütüphane kullanmadan yazılmıştır (yalnızca `random`).
`matplotlib` sadece `deneyler.py` içindeki grafikler için kullanılır.

```
python sirt_cantasi_ga.py
```

Grafikler ve deney tablosu için:

```
pip install -r requirements.txt
python deneyler.py
```

`deneyler.py` çalışınca `uygunluk_egrisi.png`, `en_iyi_cozum.png`, `karsilastirma.png` ve `deney_sonuclari.txt` dosyaları oluşur.

## Veri seti

P08 (24 eşya, kapasite 6.404.180, bilinen optimum 13.549.094)
Kaynak: Kreher, D. L. & Stinson, D. R. (1998). *Combinatorial Algorithms: Generation, Enumeration, and Search*. CRC Press.
(J. Burkardt, FSU KNAPSACK_01 veri seti: https://people.sc.fsu.edu/~jburkardt/datasets/knapsack_01/knapsack_01.html)

## Parametreler

Popülasyon 100, nesil 200, çaprazlama oranı 0,8, mutasyon oranı 0,02, turnuva seçimi (3 birey), elitizm (1 birey),
kapasite aşımında onarım (alternatif: ceza). Random seed sabittir (varsayılan 9), sonuçlar tekrarlanabilir.

## Sonuç

- GA en iyi çözüm: **13.549.094** (literatür optimumu), ağırlık 6.402.560 ≤ 6.404.180
- 10 koşum ortalaması: 13.533.116 (optimuma ulaşan: 6/10)
- Açgözlü (değer/ağırlık) yöntem: 13.415.886
