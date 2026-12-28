# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

from TRSehirler import ILLER, il, mahalleler, sade, telefon
from unittest   import TestCase


class VeriTesti(TestCase):
    def test_il(self):
        for deger, ad in (
            ("izmir", "İzmir"), ("İZMİR", "İzmir"), ("IZMIR", "İzmir"), (35, "İzmir"), ("35", "İzmir"), ("01", "Adana"), ("ığdır", "Iğdır"),
            ("Hakkâri", "Hakkari"), ("Afyon", "Afyonkarahisar"), ("Afyonkarahisar", "Afyonkarahisar"), ("urfa", "Şanlıurfa"), ("içel", "Mersin")
        ):
            self.assertEqual(il(deger).ad, ad, deger)

        for deger in ("", "Kadıköy", 0, 82, -1, "3.5", "²"):
            self.assertIsNone(il(deger), deger)

        kayit = il("Çanakkale")
        self.assertEqual((kayit.plaka, kayit.telefon, kayit.bolge, kayit.buyuksehir, len(kayit.ilceler)), (17, (286,), "Marmara", None, 12))
        self.assertEqual((il(34).telefon, il(34).buyuksehir), ((212, 216), 1984))

    def test_telefon(self):
        for kod, ad in ((212, "İstanbul"), ("0216", "İstanbul"), ("286", "Çanakkale")):
            self.assertEqual(telefon(kod).ad, ad)

        for kod in (999, "", "abc"):
            self.assertIsNone(telefon(kod))

    def test_tablo(self):
        self.assertEqual([kayit.plaka for kayit in ILLER], list(range(1, 82)))
        self.assertEqual(sum(len(kayit.ilceler) for kayit in ILLER), 973)
        self.assertEqual(len({kod for kayit in ILLER for kod in kayit.telefon}), 82)

    def test_mahalleler(self):
        """Her ilçenin mahallesi var; posta kodu beş hane, ilk ikisi ilin plakası."""
        toplam = 0
        for kayit in ILLER:
            for ilce in kayit.ilceler:
                kayitlar = mahalleler(kayit.ad, ilce)
                toplam  += len(kayitlar)
                self.assertTrue(kayitlar, (kayit.ad, ilce))
                for mahalle in kayitlar:
                    self.assertRegex(mahalle.posta_kodu, rf"^{kayit.plaka:02}\d{{3}}$", (kayit.ad, ilce, mahalle))
                    self.assertTrue(mahalle.ad and mahalle.semt)

        self.assertEqual(toplam, 73538)

        self.assertEqual(mahalleler("adana", "ALADAĞ")[0], ("Akpınar Mah", "Aladağ", "01720"))
        self.assertEqual(mahalleler(42, "akşehir"), mahalleler("Konya", "Akşehir"))
        for il_adi, eski, ad in (("İstanbul", "Eyüp", "Eyüpsultan"), ("Ankara", "Kazan", "Kahramankazan"), ("Samsun", "Ondokuzmayıs", "19 Mayıs")):
            self.assertIn(ad, il(il_adi).ilceler)
            self.assertTrue(mahalleler(il_adi, eski))
            self.assertEqual(mahalleler(il_adi, eski), mahalleler(il_adi, ad))
            self.assertIsNone(il(eski))

        self.assertEqual((mahalleler("Konya", "Kadıköy"), mahalleler("yok", "Merkez")), ((), ()))

    def test_sade(self):
        for metin, beklenen in (
            ("Marmara Ereğlisi", "marmaraereglisi"), ("IĞDIR", "igdir"), ("İSTANBUL", "istanbul"), ("Hakkâri", "hakkari"),
            ("Eg\u0306il", "egil"), ("I\u0307zmir", "izmir"), ("19 Mayıs", "19mayis"), ("!? ", "")
        ):
            self.assertEqual(sade(metin), beklenen)
