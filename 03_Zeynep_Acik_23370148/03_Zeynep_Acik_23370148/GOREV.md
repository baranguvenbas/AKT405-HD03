# Zeynep Açık — 23370148

## Ara rapordaki sorumluluk

- R00–R06 hazır reasürans tekliflerinin modellenmesi
- Özgün reasürans sözleşme yapısının geliştirilmesi
- 400 senaryoluk fiyatlama havuzundan prim ve tahsilat hesapları

## Bu klasördeki teslimler

- `HD03_analiz.py`: katman uygulama ve prim hesaplama motoru
- `reasurans_teklifleri.csv`: R00–R06 teklif girdileri
- `anlasma_tasarimi.csv`: KENDI_01 sözleşme tanımı
- `karsilastirma.csv`: tüm tasarım metrikleri
- `R00`–`R06` senaryo sonuçları
- `KENDI_01_senaryo_sonuclari.csv`: özel tasarım senaryo sonuçları

## Kontrol noktaları

- Katmanların sıralı uygulanması
- Yıllık limitlerin uygulanması
- Referans prim formülünün kullanılması
- Tahsilatın kalan kaybı aşmaması
