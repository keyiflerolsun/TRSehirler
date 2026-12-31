# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

"""Mahalle tablolarını güncel açık veriyle tamamlar: `make update`

Kaynak https://github.com/ubeydeozdmr/turkiye-api (MIT; TÜİK MEDAS ve PTT). Tabloda olmayan mahalle ve köy eklenir, posta kodu değişen
yer yeni koduna taşınır. Kayıt silinmez: kaynakta köy altı mahalleler ve sanayi bölgeleri yoktur. Posta kodu tahmin olan yer alınmaz."""

from collections    import Counter
from difflib        import SequenceMatcher
from pathlib        import Path
from urllib.request import urlopen
import json, re, sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from TRSehirler import sade

KAYNAK   = "https://raw.githubusercontent.com/ubeydeozdmr/turkiye-api/main/datasets"
TABLOLAR = Path(__file__).resolve().parents[1] / "TRSehirler/tablolar/mahalleler"
ALFABE   = {harf : sira for sira, harf in enumerate("abcçdefgğhıijklmnoöpqrsştuüvwxyz")}
AD       = re.compile(r"(.+?) ?(?:Mah(?:alle(?:si)?)?|Mh|Köyü?)\b")
# "Göllü Bucak Merkezi Köyü", "Gözecik (Sincan Bucağı) Köyü", "Merkez Bucağı Çatören Mah", "Fırat Mahellesi Mah"
FAZLALIK = re.compile(r" Bucak Merkezi| \([^()]* Bucağı\)|^(?:\S+ Bucağı|Nahiye) (?!Mah\b)| Mahellesi")
KOY      = re.compile(r"\(([^()]+) Köyü?\)")


def yer_adi(ad: str) -> str:
    """Kaydın yer adı, sade yazımla; köyün mahallesi köyün adını verir: "Dere Mh. (Göçerli Köyü)", "Alaca Mah (Merkez Mah) (Alaca Köyü)"."""
    return sade(koy[1]) if (koy := KOY.search(ad)) else kendi_adi(ad)


def kendi_adi(ad: str) -> str:
    """Ayraçtan önceki ad: "Hacı Hasan Mah (Kalfat Köyü)" kaydında "hacihasan"."""
    ad = FAZLALIK.sub("", ad)
    return sade(parca[1] if (parca := AD.match(ad)) else ad)


def yakin(ad: str, aday: str, esik: float) -> bool:
    return SequenceMatcher(None, ad, aday).ratio() >= esik


def benzer(ad: str, adaylar: dict[str, set[str]], kod: str, eksikler: list[str]) -> str | None:
    """Aynı yerin tablodaki öteki yazımı: "Kavakköy" ile "Kavak Köyü"; aynı posta kodunda "Temurşeyh" ile "Demirşeyh", "Gülek" ile "Kahraman
    Gülek". Eski ad birden çok yeni ada bölündüyse ("Dokurcun Çengeller", "Dokurcun Kuloğlu") yeniler ayrı yerdir."""
    kok = re.compile(r"(?<=.)(koyu|koy|mah)$")
    for aday in adaylar:
        if kok.sub("", aday) == kok.sub("", ad):
            return aday

    ayni_kod = [aday for aday, kodlar in adaylar.items() if kod in kodlar]
    if es := next((aday for aday in ayni_kod if yakin(ad, aday, 0.75)), None):
        return es

    for aday in ayni_kod:
        if min(len(ad), len(aday)) >= 5 and (ad in aday or aday in ad and sum(aday in eksik for eksik in eksikler) == 1):
            return aday


def sira(ad: str) -> list[int]:
    return [ALFABE.get(harf, -1) for harf in ad.replace("İ", "i").replace("I", "ı").lower()]


def ekle(satirlar: list[list], ilce: str, ad: str, kod: str) -> None:
    """Adı, ilçede o posta kodunu en çok taşıyan semte yazar; kod ilçede yeniyse kendi satırını açar."""
    semtler = Counter({satir[1] : len(satir[3]) for satir in satirlar if satir[0] == ilce and satir[2] == kod})
    if not semtler:
        yeni = [ilce, "Merkezköyler" if ad.endswith(" Köyü") else ilce, kod, [ad]]
        satirlar.insert(max(no for no, satir in enumerate(satirlar) if satir[0] == ilce) + 1, yeni)

        return

    semt  = semtler.most_common(1)[0][0]
    adlar = next(satir[3] for satir in satirlar if satir[:3] == [ilce, semt, kod])
    adlar.insert(next((no for no, var in enumerate(adlar) if sira(var) > sira(ad)), len(adlar)), ad)


def tamamla(satirlar: list[list], ilce: str, guncel: list[tuple[str, str, str, bool]]) -> tuple[list[str], list[str]]:
    """İlçenin eksiklerini `satirlar`a işler; `guncel` (ad, tür, posta kodu, kod resmî mi). Eklenen ve kodu değişen kayıtları döndürür."""
    var, yeni = {}, {}
    mahalle   = set()  # (ad, posta kodu): eski köyün mahallesi kaynakta köyün adı olmadan durabilir
    for ait, _, kod, adlar in satirlar:
        if ait == ilce:
            for ad in adlar:
                var.setdefault(yer_adi(ad), set()).add(kod)
                mahalle.add((kendi_adi(ad), kod))

    for ad, tur, kod, resmi in guncel:
        ad = re.sub(r"\s*\(.*\)$| Mahalle(si)?$", "", ad)
        yeni.setdefault(kendi_adi(ad), []).append((f"{ad} {tur}", kod, resmi))

    eklenen, tasinan = [], []
    fazla            = {ad : kodlar for ad, kodlar in var.items() if ad not in yeni}
    eksikler         = [ad for ad in yeni if ad not in var]
    for anahtar, kayitlar in yeni.items():
        ad, kod, resmi = kayitlar[0]
        if anahtar not in var:
            # "Domaniçkozluca" Domaniç'in "Kozluca"sı, "Merkez Çatören" merkez bucağının "Çatören"idir
            if {(anahtar.removeprefix(on), kod) for on in ("", "merkez", sade(ilce))} & mahalle:
                continue

            if any(ayni == kod and aday not in yeni and yakin(anahtar, aday, 0.85) for aday, ayni in mahalle):
                continue

            if es := benzer(anahtar, fazla, kod, eksikler):
                del fazla[es]
                continue

            ekle(satirlar, ilce, ad, kod)
            eklenen.append(f"{ilce}: {ad} {kod}")
        elif resmi and len(kayitlar) == 1 and len(var[anahtar]) == 1 and kod not in var[anahtar]:
            # Yalnız tek kaydı olan yer taşınır: köy altı mahalleleri olanın hangi kaydının değiştiği bilinmez
            eskiler = [(satir, eski) for satir in satirlar if satir[0] == ilce for eski in satir[3] if yer_adi(eski) == anahtar]
            if len(eskiler) == 1:
                satir, eski = eskiler[0]
                satir[3].remove(eski)
                ekle(satirlar, ilce, eski, kod)
                tasinan.append(f"{ilce}: {eski} {satir[2]} → {kod}")

    satirlar[:] = [satir for satir in satirlar if satir[3]]

    return eklenen, tasinan


def indir(ad: str) -> list[dict]:
    with urlopen(f"{KAYNAK}/{ad}.json", timeout=60) as yanit:
        return json.load(yanit)


def main() -> None:
    ilceler = {kayit["id"] : kayit for kayit in indir("districts")}
    guncel  = {}
    for dosya, tur in (("neighborhoods", "Mah"), ("villages", "Köyü")):
        for kayit in indir(dosya):
            if (durum := kayit["postalCodeStatus"]) != "estimated":
                ilce = ilceler[kayit["districtId"]]
                guncel.setdefault((ilce["provinceId"], sade(ilce["name"])), []).append(
                    (kayit["name"], tur, kayit["postalCode"], durum == "official")
                )

    eklenen, tasinan = [], []
    for dosya in sorted(TABLOLAR.glob("*.tsv")):
        satirlar = [[*satir[:3], satir[3].split("|")] for satir in (metin.split("\t") for metin in dosya.read_text("utf-8").splitlines())]
        for ilce in dict.fromkeys(satir[0] for satir in satirlar):
            yeni, degisen = tamamla(satirlar, ilce, guncel[int(dosya.stem), sade(ilce)])
            eklenen += [f"{dosya.stem} {kayit}" for kayit in yeni]
            tasinan += [f"{dosya.stem} {kayit}" for kayit in degisen]

        dosya.write_text("".join("\t".join([*satir[:3], "|".join(satir[3])]) + "\n" for satir in satirlar), "utf-8")

    print(*(f"+ {kayit}" for kayit in eklenen), *(f"~ {kayit}" for kayit in tasinan), sep="\n")
    print(f"{len(eklenen)} yer eklendi, {len(tasinan)} yerin posta kodu değişti")


if __name__ == "__main__":
    main()
