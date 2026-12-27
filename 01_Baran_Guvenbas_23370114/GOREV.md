# Baran Güvenbaş — 23370114

## Ara rapordaki sorumluluk

- Operasyonel tabloların birleştirilmesi
- Veri temizleme ve anomali uzlaştırma kurallarının kodlanması
- 1 Kasım 2026 aktif portföy evreninin hazırlanması

## Bu klasördeki teslimler

- `HD03_veri_temizleme.py`: temizleme ve veri doğrulama kodu
- `risk_portfoyu.csv`: aktif portföy ham girdisi
- `veri_temizleme_kaydi.csv`: 58 tekrar ve 58 negatif maruziyet kaydı sonucu
- `veri_validation.json`: doğrulama özeti

## Kontrol noktaları

- 11.562 satırın korunması
- 11.504 benzersiz poliçe sayısı
- Tam tekrarların poliçe düzeyinde tek kayda indirilmesi
- Negatif maruziyet kayıtlarının otomatik düzeltilmemesi
