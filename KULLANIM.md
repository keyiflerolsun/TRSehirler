# TRSehirler kullanımı

## Örnekler

```python
from TRSehirler import bul, il, mahalleler, telefon

il("izmir").plaka                          # 35
il(17).ilceler                             # ('Ayvacık', 'Bayramiç', 'Biga', …)
telefon(212).ad                            # 'İstanbul'
bul("Ümraniye'de nöbetçi eczane").ilceler  # (Ilce(il='İstanbul', ad='Ümraniye'),)
mahalleler("Konya", "Akşehir")[0]          # Mahalle(ad='Alanyurt Mah', semt='Akşehir', posta_kodu='42570')
```

```bash
uvx trsehirler il izmir
uvx trsehirler bul "Ümraniye'de nöbetçi eczane" --json
uvx trsehirler mahalleler Konya Akşehir
```

## İşlevler

| İşlev | Döner | Bulunamazsa |
|---|---|---|
| `il(ad ya da plaka)` | `Il`: `plaka`, `ad`, `telefon`, `bolge`, `buyuksehir` (yıl), `ilceler` | `None` |
| `telefon(alan kodu)` | `Il` | `None` |
| `bul(yazı)` | `Yer`: `il`, `ilceler`, `kalan` | `il` ve `ilceler` boş |
| `mahalleler(il, ilçe)` | `Mahalle` listesi: `ad`, `semt`, `posta_kodu` | boş |
| `ILLER` | plaka sırasıyla 81 `Il` | |
| `Bulucu(tablo)` | `bul`un kurallarıyla kendi il ve ilçe tablonda arar | |

```python
from TRSehirler import bul, il

il("IZMIR") == il("izmir")          # True: harf büyüklüğü ve Türkçe harf ayrımı yok
il("Antep").ad                      # 'Gaziantep': halk arasındaki ve eski adlar da bulunur
bul("umraniyedeki eczane").ilceler  # (Ilce(il='İstanbul', ad='Ümraniye'),): ekler tanınır
bul("Ereğli").ilceler               # Konya ve Zonguldak: aynı adlı ilçelerin hepsi
bul("pazar günü").ilceler           # (): gündelik sözcük olan ad tek başına yer sayılmaz
bul("Rize Pazar").ilceler           # (Ilce(il='Rize', ad='Pazar'),): iliyle ya da kesme işaretli ekiyle sayılır
```

## Veri

Mahalle, köy ve posta kodları PTT'nin listesidir; 2025 idari bölünmesindeki yeni yerler [turkiye-api](https://github.com/ubeydeozdmr/turkiye-api) verisiyle (TÜİK, PTT) eklenir. Kapanan bir mahalle listede kalmış olabilir. Resmî işlemde [güncel kaynağa](https://postakodu.ptt.gov.tr) bakın.
Bütün tablolar [sarslanoglu/turkish_cities](https://github.com/sarslanoglu/turkish_cities) (MIT) verisinden türedi.

## 0.1.8 ve öncesinden geçiş

`Sehir` sınıfı kalktı. Eski sürüm PyPI'de duruyor: `pip install TRSehirler==0.1.8`.

| 0.1.8 ve öncesi | Tarihli sürümler |
|---|---|
| `Sehir().il("Çanakkale")` | `il("Çanakkale")` |
| `Sehir().plaka(17)` | `il(17)` |
| `Sehir().telefon(286)` | `telefon(286)` |
| `Sehir().ilce("Lapseki")` | `bul("Lapseki")` |
| `sehir.gorsel(…)`, `sehir.tablo(…)` | `trsehirler il 17`, `trsehirler il 17 --json` |
| `sehir.anahtarlar()` | `Il._fields` |
| `sehir.nesne(…).il` | `il(17).ad` |
| `{"Hata": …}` | `None` ya da boş sonuç |
| `"Afyon"` | `"Afyonkarahisar"` (`il("afyon")` yine bulur) |
