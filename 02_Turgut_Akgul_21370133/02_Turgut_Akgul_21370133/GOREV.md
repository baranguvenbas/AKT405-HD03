# Turgut Akgül — 21370133

## Ara rapordaki sorumluluk

- Şirket risk görüşünün oluşturulması
- Tarihsel sıklık/şiddet analizi
- Bağımsız kayıp/rücu-sovtaj simülasyon motoru
- Beklenen maliyet, kuyruk kaybı ve finansman aşımı metrikleri

## Bu klasördeki teslimler

- `HD03_veri_temizleme.py`: tarihsel risk görüşü kodu
- `HD03_analiz.py`: senaryo ve risk metrikleri kodu
- `sirket_risk_gorusu.csv`: sıklık, şiddet ve maruziyet sonuçları
- `karsilastirma.csv`: tasarım bazlı risk ve maliyet metrikleri
- `validation.json`: 400 senaryo ve detay doğrulaması

## Kontrol noktaları

- Senaryo ağırlıkları toplamı 1
- 400 benzersiz senaryo
- Detay kayıp toplamlarının senaryo toplamlarıyla uyumu
- 140 milyon TL finansman aşım hesapları
