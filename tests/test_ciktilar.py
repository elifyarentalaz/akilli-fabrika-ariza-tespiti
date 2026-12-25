"""Teslim dosyalarının verilerle ve birbirleriyle tutarlılığını kontrol eder.

Ek paket gerekmez: python -m unittest discover tests
"""
import csv
import json
import unittest
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent


def oku(ad):
    with open(KOK / ad, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class CiktiTestleri(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ozet = json.loads((KOK / "ozet.json").read_text(encoding="utf-8"))

    def test_ariza_tahminleri_test_satirlariyla_eslesiyor(self):
        tahmin = oku("tahmin_ariza.csv")
        self.assertEqual([r["id"] for r in tahmin], [r["id"] for r in oku("test.csv")])
        self.assertEqual({r["ariza"] for r in tahmin}, {"0", "1"})

    def test_kume_tahminleri_makinelerle_eslesiyor(self):
        tahmin = oku("tahmin_kume.csv")
        self.assertEqual([r["id"] for r in tahmin], [r["id"] for r in oku("kumeleme.csv")])
        beklenen = {str(k) for k in range(self.ozet["kumeleme"]["kume_sayisi"])}
        self.assertEqual({r["kume"] for r in tahmin}, beklenen)

    def test_secilen_model_en_yuksek_skorlu(self):
        s = self.ozet["siniflandirma"]
        en_iyi = max(s["denenen_modeller"], key=lambda m: m["dogrulama_f1"])
        self.assertEqual(s["secilen_model"], en_iyi["model"])

    def test_sizinti_sutunu_modele_girmiyor(self):
        self.assertIn("teknisyen_cagrildi", self.ozet["veri_hazirlik"]["cikarilan_sutunlar"])
        self.assertNotIn("teknisyen_cagrildi", self.ozet["siniflandirma"]["en_onemli_3_ozellik"])


if __name__ == "__main__":
    unittest.main()
