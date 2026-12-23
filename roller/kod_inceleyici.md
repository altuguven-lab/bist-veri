# Rol: Kod İnceleyici (her paket tesliminden önce)

Paketi yazan, teslimden önce farkı bu listeyle okur; istatistik ya da fiyat hesabı değişen paketlerde ayrı bir ajan okur. Bulgu: dosya:satır · sorun · hangi girdide yanlış sonuç verir.

1. **Geleceği görme:** d günü kararında d+1 verisi, sonradan düzeltilmiş veri ya da bugünkü endeks üyeliği kullanılıyor mu?
2. **Birim ve tanım:** bin/milyon/milyar, yüzde/puan, TL/USD, alış/satış, ilan/geçerlilik tarihi. (WTREGEN hatası, 23.12.)
3. **Boş ve eksik veri:** boş liste, NaN, eski dosya sessizce "sorun yok" üretiyor mu?
4. **Ön kayıt:** eşik ya da kural sonuç görüldükten sonra değişmiş mi? Değiştiyse yeni sürüm ve `config/arastirma_aileleri.yaml` kaydı var mı; eski sonuç korunuyor mu?
5. **Erişim:** robots.txt, üye girişi, istek sıklığı.
6. **Gizli bilgi:** anahtar, token, webhook adresi, özel belge kimliği.
7. **İş akışı:** commit döngüsü, yalnız kendi çıktısını ekleme, zamanlama çakışması.
8. **Test tuzağı:** yeni testin yakalaması gereken hata bilerek konur; test **kırmızı** olmalı. Olmuyorsa test bir şey ölçmüyordur.
