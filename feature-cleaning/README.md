# Ödev 1 — Feature temizleme

Dersin `9FeatureSelection/feature_clean.py` dosyasında verilen küçük veri setine bir sabit sütun ve bir kimlik sütunu ekledim. Her sütunda kaç farklı değer olduğunu `nunique()` ile saydım. En fazla bir farklı değeri olan sütunları ve her satırında farklı değer olan sütunları çıkardım.

Boş değerleri farklı bir değer saymadım. Bu yüzden yalnızca bir dolu değeri olan `id_group` da çıkarıldı. `row_id` ise her satırda farklı olduğu için çıkarıldı. Sonuçta `group` ve `val` kaldı. Veri seti 5 sütundan 2 sütuna düştü ve 5 satır korundu.

```bash
python -m pip install -r requirements.txt
python feature_clean.py
```

Program temizlenmiş örnek veriyi `cleaned_data.csv` dosyasına kaydeder.
