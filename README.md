# 🏙️ TRSehirler

[![Boyut](https://img.shields.io/github/repo-size/keyiflerolsun/TRSehirler?logo=git&logoColor=white&label=Boyut)](#)
[![Görüntülenme](https://komarev.com/ghpvc/?username=keyiflerolsun-TRSehirler&label=Görüntülenme&color=007ec6&style=flat)](#)
<a href="https://KekikAkademi.org/Kahve" target="_blank"><img src="https://img.shields.io/badge/☕️-Kahve Ismarla-ffdd00" title="☕️ Kahve Ismarla" style="padding-left:5px;"></a>

[![PyPI](https://img.shields.io/pypi/v/TRSehirler?logo=pypi&logoColor=white&label=PyPI)](https://pypi.org/project/TRSehirler)
[![PyPI - Yüklenme](https://img.shields.io/pypi/dm/TRSehirler?logo=pypi&logoColor=white&label=Yüklenme)](https://pypi.org/project/TRSehirler)
[![Python Version](https://img.shields.io/pypi/pyversions/TRSehirler?logo=python&logoColor=white&label=Python)](#)
[![Lisans](https://img.shields.io/pypi/l/TRSehirler?logo=gnu&logoColor=white&label=Lisans)](#)
[![PyPI Yükle](https://github.com/keyiflerolsun/TRSehirler/actions/workflows/pypiYukle.yml/badge.svg)](https://github.com/keyiflerolsun/TRSehirler/actions/workflows/pypiYukle.yml)

*Türkiye'nin 81 ili, 973 ilçesi ve 73.538 mahalle ile köyü; plakadan, alan kodundan ya da yazının içinden. Bağımlılığı yok, ağa çıkmaz.*

```python
from TRSehirler import bul, il, mahalleler, telefon

il("izmir").plaka                          # 35
il(17).ilceler                             # ('Ayvacık', 'Bayramiç', 'Biga', …)
telefon(212).ad                            # 'İstanbul'
bul("Ümraniye'de nöbetçi eczane").ilceler  # (Ilce(il='İstanbul', ad='Ümraniye'),)
mahalleler("Konya", "Akşehir")[0]          # Mahalle(ad='Alanyurt Mah', semt='Akşehir', posta_kodu='42570')
```

## Ne nerede

| Yer | Ne |
|---|---|
| `TRSehirler/` | Paket ve `trsehirler` komutu |
| `TRSehirler/tablolar/` | İl, ilçe, mahalle ve posta kodu tabloları |
| `tools/` | Tabloları güncel açık veriyle tamamlayan betik |
| [KULLANIM.md](https://github.com/keyiflerolsun/TRSehirler/blob/master/KULLANIM.md) | Bütün işlevler, verinin kaynağı ve eski sürümden geçiş |

## Ne yapmak istiyorsan

| Amaç | Yol |
|---|---|
| Projeye ekle | `uv add TRSehirler` ya da `pip install TRSehirler` (Python 3.14+) |
| Komutu kalıcı kur | `uv tool install TRSehirler`, sonra `trsehirler --help` |
| Betikten ya da ajandan kullan | `--json` tek JSON yazar; çıkış kodu 0 bulundu, 1 bulunamadı, 2 yanlış kullanım |
| async kodda kullan | async kodda da doğrudan çağrılır, `await` gerekmez |
| Depoda çalış | `make` yaz |

## 💸 Bağış Yap

**[☕️ Kahve Ismarla](https://KekikAkademi.org/Kahve)**

## 🌐 Telif Hakkı ve Lisans

* *Copyright (C) 2026 by* [keyiflerolsun](https://github.com/keyiflerolsun) ❤️️
* [GNU GENERAL PUBLIC LICENSE Version 3, 29 June 2007](https://github.com/keyiflerolsun/TRSehirler/blob/master/LICENSE) *Koşullarına göre lisanslanmıştır..*

## ♻️ İletişim

*Benimle iletişime geçmek isterseniz, **Telegram**'dan mesaj göndermekten çekinmeyin;* [@keyiflerolsun](https://t.me/KekikKahve)

##

> **[@KekikAkademi](https://t.me/KekikAkademi)** *için yazılmıştır..*
