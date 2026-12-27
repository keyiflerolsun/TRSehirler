# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

"""Türkiye'nin il, ilçe ve mahalleleri; bağımlılıksız ve ağsız.

Paket yapısı:
- veri.py     : il kayıtları, plaka ve alan kodu, mahalle tabloları
- yer.py      : serbest yazıda il ve ilçe bulma
- yazi.py     : adların karşılaştırıldığı sade yazım
- terminal.py : `trsehirler` komutu
- tablolar/   : iller.tsv ve il başına mahalle dosyası"""

from .veri import ILLER, Il, Mahalle, il, mahalleler, telefon
from .yazi import sade
from .yer  import Bulucu, Ilce, Yer, bul

__all__ = ["ILLER", "Bulucu", "Il", "Ilce", "Mahalle", "Yer", "bul", "il", "mahalleler", "sade", "telefon"]
