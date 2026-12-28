# HD03 — Kişilere Ayrılmış Görevler

İş yükü 5 eşit çalışma hattına ayrılmıştır. Her üye, kendi çıktısını ve doğrulama kaydını üretir; birleşik sonuçlar ortak raporda gösterilir.

| Üye | Ana sorumluluk | Teslimler | Doğrulama |
|---|---|---|---|
| Baran Güvenbaş (23370114) | Veri hazırlama, temizleme, anomali uzlaştırma | `veri_temizleme_kaydi.csv`, aktif 11.504 poliçelik evren, 58 tekrar/58 negatif maruziyet kaydı | Satır sayıları, anahtar bütünlüğü, tarih sınırı kontrolü |
| Turgut Akgül (21370133) | Tarihsel sıklık/şiddet, şirket risk görüşü, risk metrikleri | `sirket_risk_gorusu.csv`, beklenen maliyet, P95/P99, finansman aşımı | Senaryo ağırlığı, 400 senaryo, 140 milyon TL aşım kontrolü |
| Zeynep Açık (23370148) | R00–R06 teklifleri, özel tasarım, prim/tahsilat hesabı | `karsilastirma.csv`, `anlasma_tasarimi.csv`, `KENDI_01` senaryo sonuçları | Katman sırası, yıllık limit, referans prim formülü |
| Sezin Güneş (22370024) | Ortak afet, bağımlılık, stres/kuyruk duyarlılığı | `ortak_olay_ozeti.csv`, `bootstrap_guven_araligi.csv`, ortak olay etkisi yorumu | Olay anahtarı, geniş afet sayısı, bootstrap tekrarlanabilirliği |
| Zeynep Sude Çapraz (22370023) | Rapor, README, katkı kaydı, teslim bütünlüğü | `HD03_Nihai_Rapor.md`, `README.md`, `KATKILAR.txt`, sonuç tablosu kontrolü | Dosya yolları, komutlar, metrik tutarlılığı, teslim kontrolü |

## Zaman sırası

1. **Baran:** veri temizleme ve anomali kararı.
2. **Turgut:** tarihsel risk görüşü ve temel metrikler.
3. **Zeynep Açık:** teklifleri ve özel tasarımı çalıştır.
4. **Sezin:** ortak olay, bootstrap ve belirsizlik analizi.
5. **Zeynep Sude:** rapor, README ve katkı bütünlüğü.

## Birleşik teslim kontrolü

- `HD03_ogrenci_paketi/cikti/validation.json` kontrolü.
- `HD03_ogrenci_paketi/cikti/veri_validation.json` kontrolü.
- 400 senaryo ve 797.526 detay satırı doğrulanır.
- Hazır teklifler ile özel tasarım aynı kayıp yollarında karşılaştırılır.
- Rapordaki sayılar `karsilastirma.csv` ile aynıdır.
- Her öğrenci yaptığı anlamlı değişikliği kendi Git kimliğiyle commit etmelidir.
