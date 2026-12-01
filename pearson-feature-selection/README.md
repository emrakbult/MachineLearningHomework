# Ödev 2 — Pearson ile özellik seçimi

Dersin `9FeatureSelection/pearson_correlation.py` dosyasındaki California Housing veri setini kullandım. Her özelliğin `MedHouseVal` ile Pearson korelasyonunu hesapladım. Mutlak korelasyonu **0,50 ve üzeri** olan özellikleri seçtim. Böylece negatif yöndeki güçlü ilişkiler de seçime dahil ediliyor.

`MedInc` yaklaşık **0,688** korelasyonla eşiği geçen tek özellik oldu. Yeni veri seti 20.640 satırdan oluşuyor ve `MedInc` ile hedef sütun `MedHouseVal` değerlerini içeriyor. Korelasyon matrisi `pearson_heatmap.png` dosyasında görülebilir.

```bash
python -m pip install -r requirements.txt
python pearson_correlation.py
```

Program ilk çalıştırmada veriyi scikit-learn üzerinden indirir ve `selected_features.csv` dosyasını üretir.
