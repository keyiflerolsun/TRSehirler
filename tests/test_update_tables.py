# Bu araç @keyiflerolsun tarafından | @KekikAkademi için yazılmıştır.

from pathlib  import Path
from unittest import TestCase
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from update_tables import tamamla


class TabloGuncellemeTesti(TestCase):
    def test_tamamla(self):
        """Yeni yer sırasına girer, kodu değişen taşınır, yazımı farklı olan ikinci kez eklenmez, kaynakta olmayan kalır; ikinci koşu boştur."""
        satirlar = [
            ["Bor", "Bor", "51700", ["Acıgöl Mah", "Canbazlı Mah", "Şeker Mah"]],
            ["Bor", "Merkezköyler", "51702", ["Dere Mh. (Kavak Köyü)", "Eski Köyü"]],
            ["Ulukışla", "Ulukışla", "51900", ["Yeni Mah"]],
        ]
        guncel   = [
            ("Acıgöl", "Mah", "51700", True), ("Cambazlı", "Mah", "51700", True), ("Çay Mahallesi", "Mah", "51700", True),
            ("Şeker", "Mah", "51710", True), ("Kavakköy", "Köyü", "51702", True), ("Çukur", "Köyü", "51702", False)
        ]
        eklenen, tasinan = tamamla(satirlar, "Bor", guncel)
        self.assertEqual(eklenen, ["Bor: Çay Mah 51700", "Bor: Çukur Köyü 51702"])
        self.assertEqual(tasinan, ["Bor: Şeker Mah 51700 → 51710"])
        self.assertEqual(satirlar, [
            ["Bor", "Bor", "51700", ["Acıgöl Mah", "Canbazlı Mah", "Çay Mah"]],
            ["Bor", "Merkezköyler", "51702", ["Çukur Köyü", "Dere Mh. (Kavak Köyü)", "Eski Köyü"]],
            ["Bor", "Bor", "51710", ["Şeker Mah"]],
            ["Ulukışla", "Ulukışla", "51900", ["Yeni Mah"]],
        ])
        self.assertEqual(tamamla(satirlar, "Bor", guncel), ([], []))

    def test_koyun_mahallesi_ikinci_kez_eklenmez(self):
        """Çift ayraçta köyün adı sondadır; eski köyün mahallesi aynı posta koduyla köysüz gelirse aynı yerdir, başka kodla gelirse değildir."""
        satirlar = [["Merkez", "Merkezköyler", "23100", ["Alaca Mah (Merkez Mah) (Alaca Köyü)", "Hacı Hasan Mah (Kalfat Köyü)"]]]
        guncel   = [("Alaca", "Köyü", "23100", True), ("Kalfat", "Köyü", "23100", True), ("Hacı Hasan", "Mah", "23100", True)]
        self.assertEqual(tamamla(satirlar, "Merkez", guncel), ([], []))
        self.assertEqual(tamamla(satirlar, "Merkez", [*guncel[:2], ("Hacı Hasan", "Mah", "23200", True)])[0], ["Merkez: Hacı Hasan Mah 23200"])

    def test_bucak_ve_ilce_adi_yer_adina_girmez(self):
        satirlar = [["Bor", "Merkezköyler", "51702", ["Göllü Bucak Merkezi Köyü", "Gözecik (Sincan Bucağı) Köyü", "Kozluca Köyü", "Merkez Bucağı Çatören Mah"]]]
        guncel   = [
            ("Göllü", "Köyü", "51702", True),
            ("Gözecik", "Köyü", "51702", True),
            ("Borkozluca", "Köyü", "51702", True),
            ("Çatören", "Mah", "51702", True)
        ]
        self.assertEqual(tamamla(satirlar, "Bor", guncel), ([], []))

    def test_yeni_yazimi_ayni_yer(self):
        """Eski yazımı kaynakta duran yer ayrıdır, birden çok yeni ada bölünen yerin parçaları eklenir."""
        satirlar = [["Bor", "Bor", "51700", ["Dokurcun Mah", "Gülek Mah", "Temurşeyh Köyü"]]]
        guncel   = [(ad, "Mah", "51700", True) for ad in ("Demirşeyh", "Kahraman Gülek", "Dokurcun Çengeller", "Dokurcun Kuloğlu")]
        self.assertEqual(tamamla(satirlar, "Bor", guncel)[0], ["Bor: Dokurcun Çengeller Mah 51700", "Bor: Dokurcun Kuloğlu Mah 51700"])

    def test_tahmini_kod_tasimaz(self):
        satirlar = [["Bor", "Bor", "51700", ["Şeker Mah"]]]
        self.assertEqual(tamamla(satirlar, "Bor", [("Şeker", "Mah", "51710", False)]), ([], []))
