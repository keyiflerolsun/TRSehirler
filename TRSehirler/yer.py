# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

"""Serbest yazıda il ve ilçe bulma."""

from .veri           import BASKA_AD, ILCE_BASKA_AD, ILLER
from .yazi           import sade
from collections.abc import Collection, Iterable, Mapping
from typing          import NamedTuple

AYRAC = str.maketrans(",/-", "   ")
KESME = str.maketrans("’‘ʼ`´", "'''''")

# Cümlede yer adı değil sözcük olanlar: "Pazar günü", "göz kaş", "çay olur mu". Tek başına ya da iliyle yazılınca yer sayılırlar.
GUNDELIK = frozenset(
    "agri alaca arac aracta aralik aralikta bahce bahcede bala bayat bor borda bozkir bulanik cal can cat cay cayda celebi cinar cobanlar delice "
    "demirci dinar egil evren genc gole guce guney guneyde hamur han handa hani hocalar kale kalede kas kasta kavak kazan kazanda kemer kemerde keskin kiraz "
    "kose kosede kosk kula kulu kumlu kumru kure maden marmara marmarada merkez merkezde of olur orta ortada pazar pazarda pazarlar persembe "
    "saray sarayda savur selim sivasli sogut sur surda susuz tire tut ula ulas ulus uzumlu yaprakli".split()
)


class Ilce(NamedTuple):
    il : str
    ad : str


class Yer(NamedTuple):
    il      : str | None  # yazıda geçen il
    ilceler : tuple[Ilce, ...]  # yazıya uyan ilçeler; il yazılmadıysa aynı adı taşıyanların hepsi
    kalan   : str  # il dışındaki yazı; cümlede yalnız ilçenin geçtiği yer


class Bulucu:
    """Yazıdaki yeri il → ilçe adları tablosunda arar. Paketin kendi tablosu için `bul` yeter; kendi tablosu olan (ör. bir kaynağın ilçe
    listesi) aynı kuralları onunla kullanır.

    Afyon, Antep ya da Eyüpsultan gibi ortak kısa, eski ve yeni adlar her tabloda bulunur. `baska_ad` yalnız o tabloya özgü adları (sade
    yazım → tablodaki adın sade yazımı), `gundelik` cümle içinde yer sayılmayan sözcükleri verir."""

    def __init__(self, tablo: Mapping[str, Iterable[str]], baska_ad: Mapping[str, str] = {}, gundelik: Collection[str] = ()):
        self.gundelik = frozenset(gundelik)
        self.iller    = {sade(il) : il for il in tablo}
        self.ilceler  = {}
        for il, adlar in tablo.items():
            for ad in adlar:
                self.ilceler.setdefault(sade(ad), []).append(Ilce(il, ad))

        for kisa, ad in baska_ad.items():
            for dizin in (self.iller, self.ilceler):
                if ad in dizin:
                    dizin[kisa] = dizin[ad]

        # Ortak adlar iki yönlüdür: tablo "Eyüp" de yazsa "Eyüpsultan" da yazsa ikisi de bulunur. Tablodaki ad önceliklidir.
        for dizin, adlar in ((self.iller, BASKA_AD), (self.ilceler, ILCE_BASKA_AD)):
            for ciftler in adlar.items():
                for ad, oteki in (ciftler, ciftler[::-1]):
                    if oteki in dizin:
                        dizin.setdefault(ad, dizin[oteki])

    @staticmethod
    def _ara(dizin: dict, sozcukler: list[str], sadeler: list[str]):
        """Adın kendisi, kesme işaretinden sonraki eki ve sondaki "-de/-da/-deki" eki atılmış hâlleri: "Van'ın", "vanda", "ereğlisinde"."""
        ad = "".join(sadeler)
        if ad in dizin:
            return dizin[ad]

        if "'" in sozcukler[-1]:
            govde = "".join(sadeler[:-1]) + sade(sozcukler[-1].partition("'")[0])
            if govde in dizin:
                return dizin[govde]

        govde = ad.removesuffix("ki")
        if govde[-2:] not in ("da", "de", "ta", "te"):
            return None

        return dizin.get(govde[:-2]) or (dizin.get(govde[:-3]) if govde[-3:-2] == "n" else None)

    def _ilce(self, sozcukler: list[str], sadeler: list[str], il: str | None = None) -> tuple[Ilce, ...]:
        if not sozcukler:
            return ()

        return tuple(ilce for ilce in self._ara(self.ilceler, sozcukler, sadeler) or () if il in (None, ilce.il))

    def bul(self, metin: str, cumle: bool = True) -> Yer:
        """Yazıdaki il ve ona uyan ilçeler; hiçbiri yoksa `il` ve `ilceler` boştur. `cumle` kapalıysa yazının tamamı yer adı olmalıdır."""
        ciftler   = [(sozcuk, yazi) for sozcuk in metin.translate(AYRAC).translate(KESME).split() if (yazi := sade(sozcuk))]
        sozcukler = [sozcuk for sozcuk, _ in ciftler]
        sadeler   = [yazi for _, yazi in ciftler]
        if not sozcukler:
            return Yer(None, (), "")

        il = self._ara(self.iller, sozcukler[:1], sadeler[:1])
        if il and (ilceler := self._ilce(sozcukler[1:], sadeler[1:], il) or self._ilce(sozcukler[1:2], sadeler[1:2], il)):
            return Yer(il, ilceler, " ".join(sozcukler[1:]))

        son_il = self._ara(self.iller, sozcukler[-1:], sadeler[-1:])
        if son_il and (ilceler := self._ilce(sozcukler[:-1], sadeler[:-1], son_il)):  # "Kadıköy İstanbul"
            return Yer(son_il, ilceler, " ".join(sozcukler[:-1]))

        if ilceler := self._ilce(sozcukler, sadeler):
            return Yer(None, ilceler, " ".join(sozcukler))

        if cumle and (yer := self._cumlede(sozcukler, sadeler)):
            return yer

        if il and (len(sozcukler) == 1 or (sadeler[0] in self.iller and sadeler[0] not in self.gundelik)):
            return Yer(il, (), " ".join(sozcukler[1:]))

        return Yer(None, (), " ".join(sozcukler))

    def _cumlede(self, sozcukler: list[str], sadeler: list[str]) -> Yer | None:
        """Cümlenin içindeki yer: "Ümraniye'de açık eczane var mı"."""
        iller = (self._ara(self.iller, sozcukler[sira:sira + 1], sadeler[sira:sira + 1]) for sira, yazi in enumerate(sadeler) if yazi not in self.gundelik)
        il    = next(filter(None, iller), None)
        for boy in (2, 1):
            for sira in range(len(sozcukler) - boy + 1):
                parca, yazilar = sozcukler[sira:sira + boy], sadeler[sira:sira + boy]
                if (ilceler := self._ilce(parca, yazilar, il)) and (il or "".join(yazilar) not in self.gundelik):
                    return Yer(il, ilceler, " ".join(parca))

        return Yer(il, (), "") if il else None


_BULUCU = Bulucu({kayit.ad : kayit.ilceler for kayit in ILLER}, gundelik=GUNDELIK)


def bul(metin: str) -> Yer:
    """Yazıdaki il ve ilçe: `bul("Ümraniye'de açık eczane var mı")`. Hiçbiri yoksa `il` ve `ilceler` boştur."""
    return _BULUCU.bul(metin)
