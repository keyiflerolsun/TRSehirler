# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

"""İl kayıtları ve mahalle tabloları.

`tablolar/iller.tsv` bir kez, paket açılırken okunur. Mahalle ve köyler (`tablolar/mahalleler/<plaka>.tsv`) PTT'nin posta
kodu listesidir, 2025 idari bölünmesiyle tamamlanır (`make update`). İlin mahalle dosyası ilk istekte okunur ve bellekte kalır."""

from .yazi     import sade
from functools import cache
from os        import path
from typing    import NamedTuple

TABLOLAR = path.join(path.dirname(__file__), "tablolar")

# İlin halk arasındaki ve eski adları
BASKA_AD      = {"afyon" : "afyonkarahisar", "antep" : "gaziantep", "icel" : "mersin", "maras" : "kahramanmaras", "urfa" : "sanliurfa"}
# İlçenin eski adı ve öteki yazımı
ILCE_BASKA_AD = {"eyup" : "eyupsultan", "kazan" : "kahramankazan", "ondokuzmayis" : "19mayis"}


class Il(NamedTuple):
    plaka      : int
    ad         : str
    telefon    : tuple[int, ...]  # İstanbul'da iki kod vardır
    bolge      : str
    buyuksehir : int | None  # büyükşehir olduğu yıl
    ilceler    : tuple[str, ...]


class Mahalle(NamedTuple):
    ad         : str
    semt       : str  # posta dağıtım bölgesi
    posta_kodu : str


def _satirlar(ad: str) -> list[list[str]]:
    with open(path.join(TABLOLAR, ad), encoding="utf-8") as dosya:
        return [satir.split("\t") for satir in dosya.read().splitlines()]


ILLER = tuple(
    Il(int(plaka), ad, tuple(map(int, telefon.split())), bolge, int(yil) if yil else None, tuple(ilceler.split("|")))
    for plaka, ad, telefon, bolge, yil, ilceler in _satirlar("iller.tsv")
)

_ADLAR      = {sade(kayit.ad) : kayit for kayit in ILLER}
_ADLAR     |= {kisa : _ADLAR[ad] for kisa, ad in BASKA_AD.items()}
_TELEFONLAR = {kod : kayit for kayit in ILLER for kod in kayit.telefon}


def _sayi(deger: int | str) -> int | None:
    yazi = str(deger).strip()
    return int(yazi) if yazi.isascii() and yazi.isdigit() else None


def il(deger: int | str) -> Il | None:
    """Adıyla ya da plakasıyla il: `il("izmir")`, `il(35)`, `il("35")`."""
    plaka = _sayi(deger)
    if plaka is None:
        return _ADLAR.get(sade(str(deger)))

    return ILLER[plaka - 1] if 0 < plaka <= len(ILLER) else None


def telefon(kod: int | str) -> Il | None:
    """Alan koduyla il: `telefon(212)`, `telefon("0212")`."""
    return _TELEFONLAR.get(_sayi(kod))


@cache
def _mahalle_tablosu(plaka: int) -> dict[str, list[list[str]]]:
    tablo = {}
    for ilce, *satir in _satirlar(path.join("mahalleler", f"{plaka:02}.tsv")):
        tablo.setdefault(sade(ilce), []).append(satir)

    return tablo


def mahalleler(il_adi: int | str, ilce: str) -> tuple[Mahalle, ...]:
    """İlçenin mahalle ve köyleri, posta kodlarıyla; il ya da ilçe bulunamazsa boş. Tablo PTT'nin posta kodu listesidir, 2025 idari bölünmesiyle."""
    if not (kayit := il(il_adi)):
        return ()

    aranan = sade(ilce)

    return tuple(
        Mahalle(ad, semt, posta_kodu)
        for semt, posta_kodu, adlar in _mahalle_tablosu(kayit.plaka).get(ILCE_BASKA_AD.get(aranan, aranan), ())
        for ad in adlar.split("|")
    )
