# 🏙️ TRSehirler

[![Boyut](https://img.shields.io/github/repo-size/keyiflerolsun/TRSehirler?logo=git&logoColor=white&label=Boyut)](#)
[![Görüntülenme](https://komarev.com/ghpvc/?username=keyiflerolsun-TRSehirler&label=Görüntülenme&color=007ec6&style=flat)](#)
<a href="https://KekikAkademi.org/Kahve" target="_blank"><img src="https://img.shields.io/badge/☕️-Kahve Ismarla-ffdd00" title="☕️ Kahve Ismarla" style="padding-left:5px;"></a>

[![PyPI](https://img.shields.io/pypi/v/TRSehirler?logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/TRSehirler)
[![PyPI - Yüklenme](https://img.shields.io/pypi/dm/TRSehirler?logo=pypi&logoColor=white&label=Yüklenme)](https://pypi.org/project/TRSehirler)
[![Python Version](https://img.shields.io/pypi/pyversions/TRSehirler?logo=python&logoColor=white&label=Python)](#)
[![Lisans](https://img.shields.io/pypi/l/TRSehirler?logo=gnu&logoColor=white&label=Lisans)](#)
[![PyPI Yükle](https://github.com/keyiflerolsun/TRSehirler/actions/workflows/pypiYukle.yml/badge.svg)](https://github.com/keyiflerolsun/TRSehirler/actions/workflows/pypiYukle.yml)

*Türkiye'nin 81 ili, 973 ilçesi ve 73.280 mahalle ile köyü; plakadan, alan kodundan ya da yazının içinden. Bağımlılığı yok, ağa çıkmaz.*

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

## Ne yapmak istiyorsan

| Amaç | Yol |
|---|---|
| Projeye ekle | `uv add TRSehirler` ya da `pip install TRSehirler` (Python 3.14+) |
| Komutu kalıcı kur | `uv tool install TRSehirler`, sonra `trsehirler --help` |
| Betikten ya da ajandan kullan | `--json` tek JSON yazar; çıkış kodu 0 bulundu, 1 bulunamadı, 2 yanlış kullanım |
| async kodda kullan | async kodda da doğrudan çağrılır, `await` gerekmez |
| Depoda çalış | `make` yaz |

## İşlevler

| İşlev | Döner | Bulunamazsa |
|---|---|---|
| `il(ad ya da plaka)` | `Il`: `plaka`, `ad`, `telefon`, `bolge`, `buyuksehir` (yıl), `ilceler` | `None` |
| `telefon(alan kodu)` | `Il` | `None` |
| `bul(yazı)` | `Yer`: `il`, `ilceler`, `kalan` | `il` ve `ilceler` boş |
| `mahalleler(il, ilçe)` | `Mahalle` listesi: `ad`, `semt`, `posta_kodu` | boş |
| `ILLER` | plaka sırasıyla 81 `Il` | |
| `Bulucu(tablo)` | `bul`un kurallarıyla kendi il ve ilçe tablonda arar | |

- Büyük küçük harf, Türkçe harf ve boşluk ayrımı yoktur: `IZMIR`, `izmir` ve `İzmir` aynıdır. `Afyon`, `Antep`, `İçel`, `Maraş` ve `Urfa` ile `Eyüp`, `Kazan` ve `Ondokuzmayıs` da bulunur; `Bulucu` bunları kendi tablonda da tanır.
- `bul` ekleri tanır (`Ümraniye'de`, `umraniyedeki`) ve aynı adı taşıyan ilçelerin hepsini verir: `Ereğli` Konya'da da Zonguldak'ta da vardır.
- `Of`, `Kaş`, `Pazar` gibi gündelik sözcük olan ilçeler cümle içinde tek başına yer sayılmaz; iliyle ya da kesme işaretli ekiyle yazılınca bulunur.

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

## 💸 Bağış Yap

**[☕️ Kahve Ismarla](https://KekikAkademi.org/Kahve)**

## 🌐 Telif Hakkı ve Lisans

* *Copyright (C) 2026 by* [keyiflerolsun](https://github.com/keyiflerolsun) ❤️️
* [GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007](https://github.com/keyiflerolsun/TRSehirler/blob/master/LICENSE) *Koşullarına göre lisanslanmıştır..*

## ♻️ İletişim

*Benimle iletişime geçmek isterseniz, **Telegram**'dan mesaj göndermekten çekinmeyin;* [@keyiflerolsun](https://t.me/KekikKahve)

##

> **[@KekikAkademi](https://t.me/KekikAkademi)** *için yazılmıştır..*
