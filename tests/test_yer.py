# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

from TRSehirler import ILLER, Bulucu, bul
from unittest   import TestCase


def yerler(metin: str) -> tuple:
    yer = bul(metin)
    return yer.il, [f"{ilce.il}/{ilce.ad}" for ilce in yer.ilceler]


class YerTesti(TestCase):
    def test_her_ilce_her_yazimla(self):
        """973 ilçe: iliyle, ili sonda, büyük ve küçük harfle, ekli."""
        for kayit in ILLER:
            for ilce in kayit.ilceler:
                beklenen = (kayit.ad, [f"{kayit.ad}/{ilce}"])
                buyuk    = f"{kayit.ad} {ilce}".replace("i", "İ").replace("ı", "I").upper()
                for metin in (f"{kayit.ad} {ilce}", f"{ilce}, {kayit.ad}", f"{kayit.ad}/{ilce}", buyuk, buyuk.replace("İ", "I"), f"{kayit.ad} {ilce}'de"):
                    self.assertEqual(yerler(metin), beklenen, metin)

    def test_ekler(self):
        for metin in (
            "Ümraniye", "umraniye", "ÜMRANİYE", "UMRANIYE", "Ümraniye'de", "Ümraniye’de", "umraniyede", "ÜMRANİYEDE", "UMRANIYEDE", "umraniyedeki",
            "Ümraniye'deki", "Ümraniye'nin", "Ümraniye'ye", "ÜMRANİYE'DEN", "Ümraniyede eczane var mı", "yarın Ümraniye'ye gidiyoruz"
        ):
            self.assertEqual(yerler(metin), (None, ["İstanbul/Ümraniye"]), metin)

        for metin, beklenen in (
            ("Marmara Ereğlisi'nde", (None, ["Tekirdağ/Marmaraereğlisi"])),
            ("marmara ereğlisinde", (None, ["Tekirdağ/Marmaraereğlisi"])),
            ("İstanbul'da Kadıköy", ("İstanbul", ["İstanbul/Kadıköy"])),
            ("istanbul kadıköyde açık eczane", ("İstanbul", ["İstanbul/Kadıköy"])),
            ("İzmir'den dönüyoruz", ("İzmir", [])),
            ("Van'da mısın", ("Van", [])),
            ("Samsun 19 Mayıs", ("Samsun", ["Samsun/19 Mayıs"])),
            ("urfa birecik", ("Şanlıurfa", ["Şanlıurfa/Birecik"])),
        ):
            self.assertEqual(yerler(metin), beklenen, metin)

    def test_ayni_adli_ilceler(self):
        self.assertEqual(yerler("eregli"), (None, ["Konya/Ereğli", "Zonguldak/Ereğli"]))
        self.assertEqual(yerler("Zonguldak Ereğli"), ("Zonguldak", ["Zonguldak/Ereğli"]))

    def test_ilcenin_eski_adi(self):
        for metin, beklenen in (
            ("Eyüp", (None, ["İstanbul/Eyüpsultan"])),
            ("eyüpte nöbetçi eczane", (None, ["İstanbul/Eyüpsultan"])),
            ("Ondokuzmayıs", (None, ["Samsun/19 Mayıs"])),
            ("Samsun Ondokuz Mayıs", ("Samsun", ["Samsun/19 Mayıs"])),
            ("Kazan", (None, ["Ankara/Kahramankazan"])),
            ("Ankara Kazan", ("Ankara", ["Ankara/Kahramankazan"])),
            ("bugün Kazan'a gittik", (None, ["Ankara/Kahramankazan"])),
            ("kazan kaynıyor", (None, [])),
        ):
            self.assertEqual(yerler(metin), beklenen, metin)

    def test_gundelik_sozcuk_cumlede_yer_degil(self):
        """Kısa ilçe adı cümlede sözcüktür; tek başına, iliyle ya da ekiyle yazılınca yerdir."""
        for metin in (
            "of ya bulamadım", "bor madeni nerede", "göz kaş aldırma", "eski han kapısı", "hani nerede", "pazar günü açık mı", "araç ile gidilir",
            "çay olur mu", "aralık ayında", "orta boy", "ağrı kesici", "tatlı kiraz", "teşekkürler", "merhaba nasılsın", "Vanlı mısın", "", "?!"
        ):
            self.assertEqual(yerler(metin), (None, []), metin)

        for metin, beklenen in (
            ("Of", (None, ["Trabzon/Of"])),
            ("Of'ta eczane", (None, ["Trabzon/Of"])),
            ("Kaş'a gidiyoruz", (None, ["Antalya/Kaş"])),
            ("Antalya'nın Kaş ilçesi", ("Antalya", ["Antalya/Kaş"])),
            ("Niğde Bor", ("Niğde", ["Niğde/Bor"])),
            ("Eskişehir Han", ("Eskişehir", ["Eskişehir/Han"])),
            ("Ağrı", ("Ağrı", [])),
            ("Kadıköy'de ağrı kesici", (None, ["İstanbul/Kadıköy"])),
        ):
            self.assertEqual(yerler(metin), beklenen, metin)

    def test_kalan(self):
        for metin, kalan in (("Konya Akşehir", "Akşehir"), ("Konya", ""), ("Konya yok", ""), ("yok böyle yer", "yok böyle yer")):
            self.assertEqual(bul(metin).kalan, kalan, metin)

    def test_kendi_tablosu(self):
        bulucu = Bulucu({"Kıbrıs" : ["Lefkoşa"], "Ankara" : ["Kazan", "Of"], "Hatay" : ["Antakya-Defne"]}, {"defne" : "antakyadefne"}, {"of"})
        self.assertEqual(bulucu.bul("kıbrıs lefkoşa").ilceler, (("Kıbrıs", "Lefkoşa"),))
        self.assertEqual(bulucu.bul("Kahramankazan'da").ilceler, (("Ankara", "Kazan"),))
        self.assertEqual(bulucu.bul("bugün kazan açık").ilceler, (("Ankara", "Kazan"),))
        self.assertEqual(bulucu.bul("bugün kazan açık", cumle=False).ilceler, ())
        self.assertEqual(bulucu.bul("bugün of açık").ilceler, ())
        self.assertEqual(bulucu.bul("Hatay Defne").ilceler, (("Hatay", "Antakya-Defne"),))

    def test_ortak_adlar_her_tabloda(self):
        """Kısa, eski ve yeni ad iki yönde de bulunur; tabloda ayrı duran ad kendisi kalır."""
        bulucu = Bulucu({"Afyonkarahisar" : [], "Antep" : [], "İstanbul" : ["Eyüp"]})
        self.assertEqual([bulucu.bul(ad).il for ad in ("Afyon", "Gaziantep")], ["Afyonkarahisar", "Antep"])
        self.assertEqual(bulucu.bul("Eyüpsultan'da").ilceler, (("İstanbul", "Eyüp"),))
        ayri = Bulucu({"A" : ["Eyüp", "Eyüpsultan"]})
        self.assertEqual([ayri.bul(ad).ilceler[0].ad for ad in ("Eyüp", "Eyüpsultan")], ["Eyüp", "Eyüpsultan"])
