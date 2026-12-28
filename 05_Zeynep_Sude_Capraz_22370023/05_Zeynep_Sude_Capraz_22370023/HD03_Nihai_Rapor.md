# AKT405 Hayatdışı — HD03 Nihai Yönetim Raporu

**Risk dönemi:** 1 Kasım 2026–31 Ekim 2027  
**Grup:** Baran Güvenbaş (23370114), Turgut Akgül (21370133), Zeynep Açık (23370148), Sezin Güneş (22370024), Zeynep Sude Çapraz (22370023)  
**Tasarım seçimi:** `KENDI_01`

## 1. Yönetim özeti

Yönetimin sorunu, 2026–2027 kasko portföyü için 140 milyon TL finansman referansını aşma olasılığını azaltırken, reasürans primini 25 milyon TL bütçe referansı içinde tutmaktır.

Önerilen karar, `KENDI_01` özel tasarımdır. Tasarım, olay başına 10 milyon TL saklama ve 100 milyon TL limitli olay XL katmanı ile 120 milyon TL saklama ve 80 milyon TL limitli agregat XL katmanından oluşur. İlk katmanda yıllık 120 milyon TL tahsilat tavanı vardır.

`KENDI_01` için referans prim **12,0298 milyon TL**'dir. Prim dâhil toplam maliyetin 140 milyon TL'yi aşma olasılığı **%1**, beklenen toplam maliyet **127,337 milyon TL**, yüzde 99 şirkette kalan kayıp **120 milyon TL**'dir. Aynı risk tercihini uygulayan R05, beklenen toplam maliyeti 125,940 milyon TL ve aşım olasılığı %2 ile daha düşük tutar; ancak yüzde 99 kaybı 157,044 milyon TL'dir.

Bu nedenle:

- Beklenen maliyeti mutlak öncelik yapan yönetim için **R05** daha uygundur.
- Kuyruk riskini ve 140 milyon TL finansman sınırını daha güçlü koruyan yönetim için **KENDI_01** önerilir.
- 25 milyon TL bütçe referansı aşılmamıştır; `KENDI_01` priminin bütçeye göre 12,9702 milyon TL marjı vardır.

## 2. Karar ölçütü ve risk tercihi

Öncelik sırası:

1. Prim dâhil toplam maliyetin 140 milyon TL'yi aşma olasılığı en fazla %5.
2. Reasürans primi 25 milyon TL bütçe referansını aşmasın.
3. Beklenen toplam maliyet mümkün olduğunca düşük olsun.
4. Yüzde 95/yüzde 99 kuyruğu ve en yüksek yüzde 1'lik kayıp dikkate alınsın.

Seçim, beklenen maliyetin tek başına değil, finansman aşımı ve kuyruk riskiyle birlikte değerlendirilmesine dayanır. `KENDI_01`, beklenen maliyet açısından R05'e göre 1,396 milyon TL pahalıdır; karşılığında aşım olasılığı %2'den %1'e iner, yüzde 99 kayıp 37,044 milyon TL azalır ve en yüksek yüzde 1'lik ortalama 77,807 milyon TL azalır.

## 3. Veri hazırlama ve şirket risk görüşü

`risk_portfoyu.csv` 11.562 satır ve 11.504 benzersiz poliçe içerir:

- 58 tam tekrarlı satır vardır; poliçe düzeyinde ilk kayıt tutulur.
- 58 satırda maruziyet günü -5'tir ve bunlar 58 benzersiz poliçeye aittir.
- Negatif maruziyetli satırlar otomatik düzeltilmez veya silinmez; kaynak poliçe tarihleriyle uzlaştırılmadan maruziyet-temelli sıklık hesabına alınmaz.

Tarihsel görüş:

| Metrik | Sonuç |
|---|---:|
| Poliçe satırı | 50.250 |
| Benzersiz poliçe | 50.000 |
| Hasar dosyası | 15.879 |
| Toplam maruziyet | 44.356,65 poliçe-yılı |
| Tarihsel hasar sıklığı | 0,357985 dosya/poliçe-yılı |
| Pozitif ödeme ortalaması | 41.920,13 nominal TL |
| Pozitif ödeme medyanı | 11.344,59 nominal TL |

Bu tarihsel sıklık/şiddet ölçüleri şirket risk görüşünün başlangıç referansı olarak kullanılmıştır; havuzdaki 400 senaryo gerçek gelecek tahmini değildir.

## 4. Reasürans hesaplama yöntemi

Her senaryo için `fiyatlama_hasar_detaylari.csv` üzerinden:

`net kayıp = tazminat - rücu/sovtaj`

Toplamı, `fiyatlama_senaryolari.csv` içindeki senaryo net kaybıyla doğrulanmıştır. Katmanlar kalan kayba sıralı uygulanır:

- `ORANSAL`: kapsam içindeki kalan kayıptan oran devreder.
- `RISK_XL`: her hasar dosyasına saklama/limit uygular.
- `OLAY_XL`: aynı senaryodaki olay toplamına saklama/limit uygular ve dosyalara orantılı dağıtır.
- `AGREGAT_XL`: senaryo toplamına saklama/limit uygular.

Yıllık limit aşılırsa tahsilatlar orantılı azaltılır. `KENDI_01` sözleşme tanımı:

| Katman | Tür | Saklama | Katman limiti | Yıllık limit |
|---|---|---:|---:|---:|
| 1 | OLAY_XL | 10.000.000 TL | 100.000.000 TL | 120.000.000 TL |
| 2 | AGREGAT_XL | 120.000.000 TL | 80.000.000 TL | — |

Referans prim formülü:

`100.000 + 25.000 × ekonomik katman sayısı + 1,12 × tahsilat ortalaması + 0,20 × nüfus standart sapması`

`KENDI_01` için tahsilat ortalaması 6,9046 milyon TL, nüfus standart sapması 20,7329 milyon TL ve prim 12,0298 milyon TL'dir.

## 5. Karşılaştırma sonuçları

Tutarlar milyon TL'dir.

| Tasarım | Prim | Beklenen kalan kayıp | Beklenen toplam maliyet | P95 kalan | P99 kalan | P99 üst-tail ort. | Aşım olasılığı |
|---|---:|---:|---:|---:|---:|---:|---:|
| R00 | 0 | 122,211 | 122,211 | 148,854 | 237,044 | 358,272 | %7,75 |
| R01 | 28,777 | 97,769 | 126,546 | 119,083 | 189,635 | 286,617 | %7,75 |
| R02 | 27,534 | 98,763 | 126,298 | 120,671 | 205,271 | 312,623 | %7,25 |
| R03 | 7,153 | 118,701 | 125,854 | 135,484 | 148,730 | 260,297 | %7,75 |
| R04 | 5,609 | 119,589 | 125,199 | 139,035 | 157,044 | 278,272 | %9,75 |
| R05 | 9,569 | 116,371 | 125,940 | 120,000 | 157,044 | 278,272 | %1,75 |
| R06 | 16,700 | 110,130 | 126,830 | 125,501 | 147,209 | 254,081 | %7,25 |
| KENDI_01 | 12,030 | 115,307 | 127,337 | 120,000 | 120,000 | 200,464 | %0,50 |

`KENDI_01` aşım olasılığı 2/400 = %0,50'dır. R05 aşım olasılığı 7/400 = %1,75'tir. R00'ın 31/400 = %7,75 aşım oranı prim dâhil değildir.

## 6. Öneri ve değişim gerekçesi

Önerilen tasarım `KENDI_01`'dır. Seçim:

- 140 milyon TL finansman sınırını aşma olasılığını %7,75'ten %0,50'ye indirir.
- Yüzde 99 kalan kaybı 237,044 milyon TL'den 120 milyon TL'ye indirir.
- 25 milyon TL bütçe referansının altında kalır.
- Beklenen toplam maliyeti R00'a göre 5,125 milyon TL artırır.
- R05'e göre beklenen toplam maliyeti 1,396 milyon TL artırır, fakat kuyruğu belirgin biçimde azaltır.

Beklenen maliyet odaklı alternatif R05'tir. R05, 25 milyon TL bütçe referansı altında 9,569 milyon TL primle beklenen toplam maliyeti 125,940 milyon TL'de tutar. R05'in aşım olasılığı %1,75'tir ve %5 hedefini sağlar. Bu nedenle yönetim, sadece beklenen maliyeti ve minimum primi öncelikliyorsa R05'i seçmelidir.

## 7. Ortak olay, kuyruğun belirsizliği ve duyarlılık

400 senaryodan 360'ında ortak olay kaybı vardır:

- Ortak olay kayıp payı ortalaması: %8,74
- En yüksek ortak olay kayıp payı: %82,31
- Tek ortak olay kayıp payı ortalaması: %6,36
- En yüksek tek ortak olay kayıp payı: %80,61
- Geniş afet bulunan senaryo sayısı: 23

Bu sonuçlar, bireysel bağımsızlık varsayımının ortak afetlerde ciddi sapma üretebileceğini gösterir. `KENDI_01` olay XL katmanı, ortak olaylar üzerindeki yoğunlaşmayı doğrudan sınırlar.

5000 yeniden örneklemli bootstrap sonuçları:

| Tasarım | P99 95% aralığı | Beklenen toplam maliyet 95% aralığı |
|---|---:|---:|
| R00 | 188,982–351,104 milyon TL | 119,473–125,741 milyon TL |
| R05 | 120,000–271,104 milyon TL | 124,235–128,292 milyon TL |
| KENDI_01 | 120,000–171,104 milyon TL | 126,115–129,021 milyon TL |

Bootstrap, 400 senaryonun aynı havuzdan yeniden örneklenmesiyle belirsizliği gösterir; bağımsız gelecek gözlemi değildir. Yüzde 99 ölçüsü yalnızca yaklaşık dört gözleme dayandığı için sonuçlar kararlı sermaye tahmini olarak kullanılmamalıdır.

## 8. Sınırlılıklar

- Havuz sentetik ve sabittir; gerçek gelecek tahmini değildir.
- 400 senaryo, yüzde 99 ve daha uç seviyelerde sınırlıdır.
- Ortak olay bağımlılığı ve geniş afetler sentetik uzman varsayımlarıdır.
- Negatif maruziyetli 58 kayıt uzlaştırılmadan sonuçlara dahil edilmemiştir.
- Tasarımın parametreleri sabit havuz üzerinde seçilmiştir; bağımsız gelecek senaryolarında performans tam doğrulanmamıştır.
- Stres şokları bu raporda uygulanmamıştır.

## 9. Yeniden üretilebilirlik

Kod ve çıktılar:

- `HD03_ogrenci_paketi/kod/HD03_veri_temizleme.py`
- `HD03_ogrenci_paketi/kod/HD03_analiz.py`
- `HD03_ogrenci_paketi/cikti/karsilastirma.csv`
- `HD03_ogrenci_paketi/cikti/anlasma_tasarimi.csv`
- `HD03_ogrenci_paketi/cikti/bootstrap_guven_araligi.csv`
- `HD03_ogrenci_paketi/cikti/ortak_olay_ozeti.csv`
- `HD03_ogrenci_paketi/cikti/veri_temizleme_kaydi.csv`
- `HD03_ogrenci_paketi/cikti/sirket_risk_gorusu.csv`

Çalıştırma komutları:

```text
python HD03_ogrenci_paketi/kod/HD03_veri_temizleme.py --data HD03_ogrenci_paketi --output HD03_ogrenci_paketi/cikti
python HD03_ogrenci_paketi/kod/HD03_analiz.py --data HD03_ogrenci_paketi --output HD03_ogrenci_paketi/cikti
```
