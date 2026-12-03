"""Anadolu Mefkuresi Külliyat CLI ve veri bütünlüğü birim testleri."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

import kulliyat_cli  # noqa: E402


class TestKulliyatCLI(unittest.TestCase):
    def test_tr_lower_turkish_i_folding(self) -> None:
        self.assertEqual(kulliyat_cli.tr_lower("İSLAMBOL VE IĞDIR"), "islambol ve ığdır")
        self.assertEqual(kulliyat_cli.tr_lower("İTTİHAD-I İSLÂM"), "ittihad-ı islâm")

    def test_check_bom_variants(self) -> None:
        self.assertEqual(kulliyat_cli.check_bom(b"\xef\xbb\xbfmerhaba"), "UTF-8 BOM")
        self.assertEqual(kulliyat_cli.check_bom(b"\xff\xfem"), "UTF-16 LE BOM")
        self.assertEqual(kulliyat_cli.check_bom(b"\xfe\xffm"), "UTF-16 BE BOM")
        self.assertIsNone(kulliyat_cli.check_bom("temiz utf-8".encode("utf-8")))

    def test_parse_anthology_100_sequential_entries(self) -> None:
        entries = kulliyat_cli.parse_anthology()
        self.assertEqual(len(entries), 100)
        self.assertEqual([int(e["no"]) for e in entries], list(range(1, 101)))
        for entry in entries:
            self.assertTrue(entry["metin"])
            self.assertTrue(entry["serh"])
            self.assertTrue(entry["link_path"])
            self.assertTrue((REPO_ROOT / entry["link_path"]).exists(), entry["link_path"])

    def test_parse_glossary_100_entries(self) -> None:
        entries = kulliyat_cli.parse_glossary()
        self.assertEqual(len(entries), 100)
        for entry in entries:
            self.assertTrue(entry["kavram"])
            self.assertTrue(entry["tanim"])
            self.assertTrue(entry["dusunur"])
            self.assertTrue((REPO_ROOT / entry["link_path"]).exists(), entry["link_path"])

    def test_collect_stats_thresholds(self) -> None:
        stats = kulliyat_cli.collect_stats()
        self.assertEqual(stats["modul_sayisi"], 5)
        self.assertGreaterEqual(stats["markdown_dosyasi"], 39)
        self.assertGreaterEqual(stats["gorsel_sayisi"], 12)
        self.assertEqual(stats["antoloji_kaydi"], 100)
        self.assertEqual(stats["sozluk_kavrami"], 100)

    def test_evaluate_ethics_gate_logic(self) -> None:
        passed = kulliyat_cli.evaluate_ethics("Kainat-AI", 4, 5, 4, 4)
        self.assertTrue(passed["gecti"])
        self.assertEqual(passed["toplam"], 17)
        self.assertEqual(passed["hard_blockers"], [])

        failed_total = kulliyat_cli.evaluate_ethics("Eksik-AI", 3, 3, 3, 2)
        self.assertFalse(failed_total["gecti"])
        self.assertEqual(failed_total["toplam"], 11)

        failed_blocker = kulliyat_cli.evaluate_ethics("Otonom-Risk", 5, 5, 5, 1)
        self.assertFalse(failed_blocker["gecti"])
        self.assertEqual(failed_blocker["toplam"], 16)
        self.assertEqual(failed_blocker["hard_blockers"], ["İnsan Onuru (Eşref-i Mahlukat)"])

        with self.assertRaises(ValueError):
            kulliyat_cli.evaluate_ethics("Gecersiz", 6, 4, 4, 4)

    def test_cmd_ethics_check_writes_json_and_card(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            out_json = tmp / "card.json"
            out_md = tmp / "MODEL_KARTI.md"
            rc = kulliyat_cli.main([
                "ethics-check",
                "--name", "Test-Sovereign-LLM",
                "--adalet", "4",
                "--merhamet", "5",
                "--emanet", "4",
                "--onur", "5",
                "--write-json", str(out_json),
                "--write-card", str(out_md),
            ])
            self.assertEqual(rc, 0)
            payload = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(payload["proje_adi"], "Test-Sovereign-LLM")
            self.assertTrue(payload["gecti"])
            md_text = out_md.read_text(encoding="utf-8")
            self.assertIn("Test-Sovereign-LLM", md_text)
            self.assertIn("ONAYLANDI", md_text)

    def test_havzalar_command_text_and_json(self) -> None:
        all_data = kulliyat_cli.collect_havzalar("tumu")
        self.assertEqual(all_data["havza_sayisi"], 10)
        self.assertEqual(all_data["mavi_zirh_sayisi"], 4)
        self.assertEqual(all_data["yesil_ruh_sayisi"], 6)
        self.assertEqual(len(all_data["sura_halkalari"]), 4)
        self.assertEqual([r["halka"] for r in all_data["sura_halkalari"]], [1, 2, 3, 4])

        with self.assertRaises(ValueError):
            kulliyat_cli.collect_havzalar("gecersiz")

        buf_text = io.StringIO()
        with contextlib.redirect_stdout(buf_text):
            rc_text = kulliyat_cli.main(["havzalar"])
        self.assertEqual(rc_text, 0)
        text_out = buf_text.getvalue()
        self.assertIn("Mavi Zırh: 4", text_out)
        self.assertIn("Yeşil Ruh: 6", text_out)
        self.assertIn("Anadolu & Trakya", text_out)
        self.assertIn("Nusantarya", text_out)
        for halka_no in range(1, 5):
            self.assertIn(f"Halka {halka_no}", text_out)

        buf_json = io.StringIO()
        with contextlib.redirect_stdout(buf_json):
            rc_json = kulliyat_cli.main(["havzalar", "--json"])
        self.assertEqual(rc_json, 0)
        parsed = json.loads(buf_json.getvalue())
        self.assertEqual(parsed["havza_sayisi"], 10)
        self.assertEqual(len(parsed["havzalar"]), 10)
        self.assertEqual(len(parsed["sura_halkalari"]), 4)

        for kanat, expected_count in (("mavi", 4), ("yesil", 6)):
            buf_f = io.StringIO()
            with contextlib.redirect_stdout(buf_f):
                rc_f = kulliyat_cli.main(["havzalar", "--kanat", kanat, "--json"])
            self.assertEqual(rc_f, 0)
            filtered = json.loads(buf_f.getvalue())
            self.assertEqual(filtered["filtre"], kanat)
            self.assertEqual(filtered["havza_sayisi"], expected_count)
            self.assertTrue(all(h["kanat"] == kanat for h in filtered["havzalar"]))
            self.assertEqual(len(filtered["sura_halkalari"]), 4)

    def test_cli_commands_succeed_on_repo(self) -> None:
        self.assertEqual(kulliyat_cli.main(["audit"]), 0)
        self.assertEqual(kulliyat_cli.main(["glossary", "Dijital Vakıf"]), 0)
        self.assertEqual(kulliyat_cli.main(["quote", "--no", "100"]), 0)
        self.assertEqual(kulliyat_cli.main(["search", "Turgut Cansever", "--limit", "5"]), 0)
        self.assertEqual(kulliyat_cli.main(["export-data", "--check"]), 0)


if __name__ == "__main__":
    unittest.main()
