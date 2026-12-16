# Mustafa Ertürk Edebiyat Arşivi

Bu depo, Mustafa Ertürk'ün eserlerini **özgün metinlerini değiştirmeden** korumak ve hızlı aramak için düzenlenmiştir.

## Dizin yapısı
- `arsiv/edebiyat-defteri/<hesap>/<eser-kimligi>.md`: Her eserin kaynak metni ve üst verisi.
- `indeks/eserler.jsonl`: Başlık, tür, hesap, tarih, etiket, kaynak URL ve dosya yolunu içeren arama indeksi.
- `scripts/`: Kaynak sitelerden izin verilen hızda aktarım ve indeks oluşturma araçları.

## Kurallar
- Yalnızca `main` dalına doğrudan commit yapılır. Branch ve PR açılmaz.
- Kaynak metin değiştirilmez. Düzenlemeler ayrı sürüm/dosyada tutulur.
- Her kayıtta kaynak URL, hesap, alınma zamanı ve mümkünse yayın tarihi saklanır.
- Aynı eser tekrar indirilirse kaynak kimliğiyle eşleştirilir; kopya oluşturulmaz.
- Arama, başlık ve tam metin üzerinden yapılır; Türkçe karakterler korunur.
- Tarama yalnızca erişim izni olan sayfalarda, robots.txt ve sitenin kullanım koşullarına uygun, düşük istek hızında yapılır. Giriş/koruma mekanizmaları aşılmaz.

## Aktarım durumu
Altyapı planı oluşturuldu. Edebiyat Defteri'ndeki iki hesabın profil bağlantıları henüz doğrulanmadığından eserler aktarılmadı.
