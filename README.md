# İşlerin Makinelere Atanması — Genetik Algoritma

Sezgisel En İyileme dersi proje ödevi (Konu 5). Hazır genetik algoritma kütüphanesi kullanılmadan, sıfırdan Python OOP sınıflarıyla geliştirilmiştir.

## Proje Yapısı
- `data.py`: 18 işin süreleri, 3 makine ve teorik alt sınır (60 dk)
- `ga/`: Sıfırdan yazılmış GA sınıfları (`Chromosome`, `Population`, `FitnessEvaluator`, `Selection`, `Crossover`, `Mutation`, `GeneticAlgorithm`)
- `reference.py`: Referans yöntem (en az yüklü makineye atayan açgözlü algoritma)
- `visualizer.py`: Sıfır bağımlılıklı SVG grafik üretici (`fitness_curve.svg`, `gantt_comparison.svg`)
- `main.py`: Adım adım Bölüm 3 demosu, 5 farklı parametre deneyi ve grafik üretimi

## Çalıştırma
```bash
python main.py
```
Çalıştırıldığında sonuçlar terminale yazdırılır ve grafikler `outputs/` klasörüne kaydedilir.
