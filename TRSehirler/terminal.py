# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

"""`trsehirler` komutu: paketin işlevleri terminalden. Çıkış kodu bulununca 0, bulunamayınca 1, yanlış kullanımda 2'dir."""

from .veri              import Il, Mahalle, il, mahalleler, telefon
from .yer               import Yer, bul
from argparse           import SUPPRESS, ArgumentParser, HelpFormatter
from importlib.metadata import version
from json               import dumps
from shutil             import get_terminal_size
from textwrap           import wrap
from typing             import Any
import os, sys

ORNEKLER = {
    "il"         : "trsehirler il izmir",
    "telefon"    : "trsehirler telefon 212",
    "bul"        : 'trsehirler bul "Ümraniye\'de nöbetçi eczane"',
    "mahalleler" : "trsehirler mahalleler Konya Akşehir",
}

# argparse'ın İngilizce hata sözleri
HATALAR = {
    "the following arguments are required: " : "eksik: ",
    "unrecognized arguments: "               : "tanınmayan: ",
    "invalid choice: "                       : "böyle bir komut yok: ",
    "(choose from "                          : "(seçenekler: ",
    ", maybe you meant "                     : ", belki ",
}


class Bicim(HelpFormatter):
    def add_usage(self, usage, actions, groups, prefix=None):
        super().add_usage(usage, actions, groups, prefix or "kullanım: ")

    def _fill_text(self, text, width, indent):
        return "\n".join(indent + satir for satir in text.splitlines())


class Ayristirici(ArgumentParser):
    def __init__(self, **ayar):
        super().__init__(formatter_class=Bicim, add_help=False, allow_abbrev=False, **ayar)
        self.girdiler   = self.add_argument_group("girdiler")
        self.secenekler = self.add_argument_group("seçenekler")
        self.secenekler.add_argument("-h", "--help", action="help", help="bu yardımı gösterir")

    def error(self, message):
        for ingilizce, turkce in HATALAR.items():
            message = message.replace(ingilizce, turkce)

        self.exit(2, f"{self.format_usage()}hata: {message.removeprefix('argument komut: ')}\nyardım: {self.prog} --help\n")


def _ayristirici() -> Ayristirici:
    ana = Ayristirici(
        prog        = "trsehirler",
        description = "Türkiye'nin il, ilçe ve mahalleleri; ağa çıkmaz.",
        epilog      = "örnekler:\n" + "\n".join(f"  {ornek}" for ornek in ORNEKLER.values()) + "\n\nçıkış kodu: 0 bulundu, 1 bulunamadı, 2 yanlış kullanım",
    )
    ana.secenekler.add_argument("--version", action="store_true", help="sürümü yazar")
    komutlar = ana.add_subparsers(title="komutlar", dest="komut", metavar="komut")

    def komut(ad: str, aciklama: str, *notlar: str) -> Ayristirici:
        alt = komutlar.add_parser(
            ad, prog=f"trsehirler {ad}", help=aciklama, description=f"{aciklama[0].replace("i", "İ").upper()}{aciklama[1:]}.", epilog="\n".join([
                f"örnek: {ORNEKLER[ad]}",
                *notlar
            ])
        )
        alt.secenekler.add_argument("--json", action="store_true", help="sonucu tek JSON olarak yazar")

        return alt

    alt = komut("il", "adı ya da plakası verilen il", "JSON alanları: plaka, ad, telefon[], bolge, buyuksehir (yıl ya da null), ilceler[]; bulunamazsa null")
    alt.girdiler.add_argument("deger", metavar="ad|plaka", help="izmir ya da 35")

    alt = komut("telefon", "alan kodu verilen il", "JSON alanları `il` komutuyla aynıdır; bulunamazsa null")
    alt.girdiler.add_argument("kod", help="212 ya da 0212")

    alt = komut(
        "bul",
        "yazının içinde geçen il ve ilçe",
        'örnek: echo "Pendikteki eczaneler" | trsehirler bul --json',
        "JSON alanları: il (yazıda geçen il ya da null), ilceler[] (il, ad; aynı adlı ilçelerin hepsi), kalan (il dışındaki yazı)",
    )
    alt.girdiler.add_argument("metin", nargs="*", default=SUPPRESS, help="aranacak yazı; verilmezse standart girdiden okunur")

    alt = komut(
        "mahalleler", "ilçenin mahalle ve köyleri, posta kodlarıyla (PTT, 2025)", "JSON: [{ad, semt, posta_kodu}]; bulunamazsa []"
    )
    alt.girdiler.add_argument("il", help="ilin adı ya da plakası")
    alt.girdiler.add_argument("ilce", nargs="+", metavar="ilçe", help="ilçenin adı")

    return ana


def _renkli() -> bool:
    return sys.stdout.isatty() and not os.environ.get("NO_COLOR") and os.environ.get("TERM") != "dumb"


def _boya(yazi: str, kod: int) -> str:
    return f"\033[{kod}m{yazi}\033[0m" if _renkli() else yazi


def _il_metni(kayit: Il) -> str:
    alanlar  = {
        "Plaka"                      : f"{kayit.plaka:02}",
        "Telefon"                    : ", ".join(map(str, kayit.telefon)),
        "Bölge"                      : kayit.bolge,
        "Büyükşehir"                 : str(kayit.buyuksehir or "değil"),
        f"{len(kayit.ilceler)} ilçe" : ", ".join(kayit.ilceler),
    }
    en       = max(map(len, alanlar)) + 2
    satirlar = [_boya(kayit.ad, 1)]
    for ad, deger in alanlar.items():
        parcalar  = wrap(deger, max(get_terminal_size().columns - en - 2, 20), break_on_hyphens=False)
        satirlar += [f"  {_boya(ad.ljust(en), 2)}{parcalar[0]}", *(" " * (en + 2) + parca for parca in parcalar[1:])]

    return "\n".join(satirlar)


def _yer_metni(yer: Yer) -> str:
    if not yer.ilceler:
        return yer.il or ""

    en = max(len(ilce.il) for ilce in yer.ilceler) + 2

    return "\n".join(f"{ilce.il.ljust(en)}{_boya(ilce.ad, 1)}" for ilce in yer.ilceler)


def _mahalle_metni(kayitlar: tuple[Mahalle, ...]) -> str:
    en = max(len(kayit.semt) for kayit in kayitlar) + 2
    return "\n".join(f"{_boya(kayit.posta_kodu, 2)}  {kayit.semt.ljust(en)}{kayit.ad}" for kayit in kayitlar)


def _json(sonuc: Any) -> str:
    match sonuc:
        case Yer():
            sonuc = sonuc._asdict() | {"ilceler" : [ilce._asdict() for ilce in sonuc.ilceler]}
        case Il():
            sonuc = sonuc._asdict()
        case tuple():
            sonuc = [kayit._asdict() for kayit in sonuc]

    return dumps(sonuc, ensure_ascii=False)


def _yaz(yazi: str) -> None:
    """Okuyan taraf boruyu erken kapatırsa (`| head`) sessizce biter."""
    try:
        print(yazi, flush=True)
    except BrokenPipeError:
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())


def main() -> int:
    ana   = _ayristirici()
    istek = ana.parse_args()
    if istek.version:
        _yaz(version("TRSehirler"))
        return 0

    match istek.komut:
        case "il":
            aranan  = istek.deger
            sonuc   = il(aranan)
            bulundu = bool(sonuc)
            metin   = _il_metni
        case "telefon":
            aranan  = istek.kod
            sonuc   = telefon(aranan)
            bulundu = bool(sonuc)
            metin   = _il_metni
        case "bul":
            if not hasattr(istek, "metin") and sys.stdin.isatty():
                ana.error("eksik: metin")

            aranan  = " ".join((" ".join(istek.metin) if hasattr(istek, "metin") else sys.stdin.read()).split())
            sonuc   = bul(aranan)
            bulundu = bool(sonuc.il or sonuc.ilceler)
            metin   = _yer_metni
        case "mahalleler":
            aranan  = f"{istek.il} / {' '.join(istek.ilce)}"
            sonuc   = mahalleler(istek.il, " ".join(istek.ilce))
            bulundu = bool(sonuc)
            metin   = _mahalle_metni
        case _:
            ana.error("eksik: komut")

    if istek.json:
        _yaz(_json(sonuc))
    elif bulundu:
        _yaz(metin(sonuc))

    if not bulundu:
        print(f"bulunamadı: {aranan}", file=sys.stderr)

    return 0 if bulundu else 1
