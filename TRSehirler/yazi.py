# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

"""Adların karşılaştırıldığı sade yazım."""

from unicodedata import normalize

HARFLER = str.maketrans("ÇĞİÖŞÜÂÎÛçğıöşüâîû", "cgiosuaiucgiosuaiu")


def sade(metin: str) -> str:
    """Büyük küçük harf, Türkçe harf, boşluk ve noktalama ayrımı olmayan yazım: "Marmara Ereğlisi" ile "MARMARAEREĞLİSİ" aynıdır."""
    yazi = metin.translate(HARFLER).lower()
    if not yazi.isascii():  # Birleşik yazılmamış harf: "g" + U+0306
        yazi = normalize("NFKD", yazi).lower()

    return yazi if yazi.isalnum() and yazi.isascii() else "".join(harf for harf in yazi if harf.isalnum())
