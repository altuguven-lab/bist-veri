# Ön kayıt: Fon performansında kalıcılık (FON_KALICILIK)

**Durum: ONAYLANDI 16.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `fon_getiri.py` yalnız bilgi üretir.

Hazırlayan: Claude, 16.12.2026 (paket158). Dayanak: Altuğ'un sorusu (16.12) — "büyük banka fonlarında nasıl seçici olunabilir". 16.12 kesitinde fonların 6–12 ay önceki sırası ile son 6 aydaki sırası arasında ilişki yoktu (Spearman −0,02); tek kesit kanıt değildir. Bu ön kayıt soruyu ileriye dönük sınar. Gözlem amaçlıdır, tavsiye değildir.

## Soru

Son 6 ayda endeks fonlarına göre en iyi performansı gösteren aktif BIST hisse fonları, **sonraki 3 ayda** da en kötülerden iyi mi?

## Veri

- TEFAS "Menkul Kıymet Yatırım Fonları — Tüm Veri" Excel çıktısı; Altuğ ayda bir elle indirip `data/fon_getiri/girdi/` altına yükler. Otomatik istek yoktur.
- Evren: Hisse Senedi Şemsiye Fonu; adında "ENDEKS" geçenler ve yabancı hisse fonları hariç; şüpheli veri (herhangi bir dönemde < −%90 ya da > +%500) hariç.
- Kıyas: Aynı görüntüdeki BIST 30/100 endeks fonlarının medyanı.

## Ölçüm

- **Oluşum (t):** Her görüntüde aktif fonlar 6 aylık getiri farkına (fon − endeks fonu medyanı) göre sıralanır; üst üçte bir (Ü) ve alt üçte bir (A).
- **İleri getiri:** t'den 91 ± 10 gün sonraki görüntüde fonun "3 Ay" getirisi − aynı görüntüdeki endeks fonu medyanı.
- **Oluşum farkı:** ort(Ü ileri) − ort(A ileri). Ölçümde bulunmayan fon (tasfiye, birleşme) sayılır ve raporlanır; sonuca girmez.
- **Plasebo:** Her oluşumda Ü ve A etiketleri karıştırılır (10.000 tekrar, tohum 20261216); p = plasebo ortalamasının gerçek ortalamaya eşit ya da üstünde olduğu oran.

## Hüküm (tek bakış)

- En az **9 oluşum** gerekir (aylık yüklemeyle ilk oluşum Aralık 2026, dokuzuncusu Ağustos 2027; ölçümü Kasım 2027).
- **KALICILIK_VAR:** ortalama fark > 0 **ve** plasebo p < 0,05 **ve** oluşumların en az üçte ikisinde fark > 0.
- Aksi hâlde **KALICILIK_YOK.** İlk hüküm sabittir.

## Yorum

- KALICILIK_YOK: Geçmiş getiriye göre fon seçmek bilgi taşımaz; varsayılan seçenek endeks fonudur, aktif fon tercihi başka gerekçeye (gider, portföy içeriği, strateji) dayanmalıdır.
- KALICILIK_VAR: Sıralama, fon seçiminde bir ölçüt olarak kullanılabilir; gerçek para kararı yine Altuğ'undur.

## Bilinen sınırlar

- Aylık oluşumların 3 aylık ileri pencereleri örtüşür; plasebo oluşum içi karıştırma yapar, oluşumlar arası bağlılığı tam yansıtmaz. Bu yüzden ek koşul (oluşumların üçte ikisi) konmuştur.
- TEFAS getirileri gider sonrası, vergi öncesidir; giriş-çıkış zamanlaması ve valör etkisi yoktur.
- Banka/diğer ayrımı yalnız raporlanır; hüküm tüm evren üzerindendir.
