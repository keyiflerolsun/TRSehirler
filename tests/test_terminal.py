# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

"""Komut gerçek süreçte koşar."""

from json       import loads
from os         import environ
from subprocess import PIPE, Popen, run
from TRSehirler import bul, il, mahalleler
from unittest   import TestCase
import sys

KOMUT = [sys.executable, "-m", "TRSehirler"]


def kos(*girdi: str, stdin: str = "") -> tuple[int, str, str]:
    sonuc = run([*KOMUT, *girdi], input=stdin, capture_output=True, encoding="utf-8", env=environ | {"PYTHONUTF8" : "1", "COLUMNS" : "80"}, timeout=30)
    return sonuc.returncode, sonuc.stdout, sonuc.stderr


class TerminalTesti(TestCase):
    def test_metin(self):
        kod, cikti, hata = kos("il", "izmir")
        self.assertEqual((kod, hata, cikti.splitlines()[:2]), (0, "", ["İzmir", "  Plaka       35"]))
        self.assertLessEqual(max(map(len, cikti.splitlines())), 80)
        self.assertNotIn("\033", cikti)
        self.assertEqual(kos("il", "35"), (0, cikti, ""))
        self.assertEqual(kos("telefon", "0232"), (0, cikti, ""))
        self.assertEqual(kos("bul", "Ümraniye'de nöbetçi eczane"), (0, "İstanbul  Ümraniye\n", ""))
        self.assertEqual(kos("bul", stdin="Pendikteki\neczaneler\n"), (0, "İstanbul  Pendik\n", ""))
        self.assertEqual(kos("bul", "Van'da"), (0, "Van\n", ""))
        self.assertIn("01720  Aladağ   Akpınar Mah\n", kos("mahalleler", "adana", "aladağ")[1])

    def test_json(self):
        for girdi, beklenen in (
            (("il", "istanbul"), il("istanbul")._asdict() | {"telefon" : [212, 216], "ilceler" : list(il(34).ilceler)}),
            (("telefon", "286"), il(17)._asdict() | {"telefon" : [286], "ilceler" : list(il(17).ilceler)}),
            (("bul", "ereğli"), {"il" : None, "ilceler" : [ilce._asdict() for ilce in bul("ereğli").ilceler], "kalan" : "ereğli"}),
            (("mahalleler", "samsun", "19", "mayıs"), [kayit._asdict() for kayit in mahalleler("Samsun", "19 Mayıs")]),
        ):
            kod, cikti, hata = kos(*girdi, "--json")
            self.assertEqual((kod, loads(cikti), hata, cikti.count("\n")), (0, beklenen, "", 1), girdi)
            self.assertNotIn("\\u", cikti)

    def test_bulunamadi(self):
        for girdi, bos in (
            (("il", "yok"), None),
            (("telefon", "999"), None),
            (("mahalleler", "konya", "yok"), []),
            (("bul", "yok"), {"il" : None, "ilceler" : [], "kalan" : "yok"})
        ):
            kod, cikti, hata = kos(*girdi)
            self.assertEqual((kod, cikti, hata.startswith("bulunamadı: ")), (1, "", True), girdi)
            kod, cikti, hata = kos(*girdi, "--json")
            self.assertEqual((kod, loads(cikti), hata.startswith("bulunamadı: ")), (1, bos, True), girdi)

    def test_yanlis_kullanim(self):
        for girdi in ((), ("il",), ("ill", "x"), ("mahalleler", "konya"), ("il", "izmir", "--fazla"), ("telefon",)):
            kod, cikti, hata = kos(*girdi)
            self.assertEqual((kod, cikti, "\nhata: " in hata, hata.startswith("kullanım: ")), (2, "", True, True), (girdi, hata))
            for ingilizce in ("usage", "required", "invalid", "unrecognized", "choose", "maybe"):
                self.assertNotIn(ingilizce, hata)

    def test_yardim(self):
        for girdi in ((), ("il",), ("telefon",), ("bul",), ("mahalleler",)):
            kod, cikti, _ = kos(*girdi, "--help")
            self.assertEqual((kod, "örnek" in cikti, "trsehirler" in cikti, "usage" in cikti, "arguments" in cikti), (0, True, True, False, False), girdi)

        self.assertIn("\nİlçenin mahalle", kos("mahalleler", "--help")[1])
        self.assertRegex(kos("--version")[1], r"^\d{4}\.\d{1,2}\.\d{1,2}(\.\d+)?\n$")

    def test_boru_erken_kapaninca_iz_yok(self):
        with Popen([*KOMUT, "mahalleler", "kastamonu", "merkez", "--json"], stdout=PIPE, stderr=PIPE) as surec:
            surec.stdout.read(1)
            surec.stdout.close()
            self.assertEqual((surec.stderr.read(), surec.wait(30)), (b"", 0))
