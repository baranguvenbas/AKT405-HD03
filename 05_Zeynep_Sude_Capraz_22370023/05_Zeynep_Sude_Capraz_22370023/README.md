# HD03 — Risk Yönetimi ve Reasürans

Bu çalışma, ara rapor gereksinimlerini nihai hale getirir: veri temizleme, şirket risk görüşü, R00–R06 tekliflerinin karşılaştırması, özel tasarım, ortak olay analizi ve bootstrap duyarlılığı.

## Gereksinimler

- Python 3.11+
- `pandas`
- `numpy`

## Çalıştırma

```text
python HD03_ogrenci_paketi/kod/HD03_veri_temizleme.py --data HD03_ogrenci_paketi --output HD03_ogrenci_paketi/cikti
python HD03_ogrenci_paketi/kod/HD03_analiz.py --data HD03_ogrenci_paketi --output HD03_ogrenci_paketi/cikti
```

## Ana dosyalar

- `HD03_Nihai_Rapor.md`: yönetim raporu
- `GOREV_PAYLASIMI.md`: kişilere ayrılmış görevler
- `HD03_ogrenci_paketi/kod/HD03_veri_temizleme.py`: veri temizleme ve tarihsel risk görüşü
- `HD03_ogrenci_paketi/kod/HD03_analiz.py`: reasürans motoru ve karşılaştırma
- `HD03_ogrenci_paketi/cikti/`: yeniden üretilen tablolar

## Veri notu

Ham veriler değiştirilmez. Temizleme kararları kodla yeniden üretilir. `hasarlar.csv` ve `policeler.csv` için CP1254 kodlama farkı, kodda UTF-8/CP1254 yedek okuma ile ele alınır.
