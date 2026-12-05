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

    def test_validate_model_card_valid_and_tampered(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            valid_json = tmp / "valid_card.json"

            # 1) ethics-check ile üretilen geçerli kart (geçti=True)
            with contextlib.redirect_stdout(io.StringIO()):
                rc_gen = kulliyat_cli.main([
                    "ethics-check",
                    "--name", "Anadolu-Sovereign-7B",
                    "--adalet", "4",
                    "--merhamet", "5",
                    "--emanet", "4",
                    "--onur", "5",
                    "--write-json", str(valid_json),
                ])
            self.assertEqual(rc_gen, 0)

            buf_ok = io.StringIO()
            with contextlib.redirect_stdout(buf_ok):
                rc_ok = kulliyat_cli.main(["validate-model-card", str(valid_json)])
            self.assertEqual(rc_ok, 0)
            self.assertIn("GEÇERLİ", buf_ok.getvalue())
            self.assertIn("Anadolu-Sovereign-7B", buf_ok.getvalue())

            buf_ok_json = io.StringIO()
            with contextlib.redirect_stdout(buf_ok_json):
                rc_ok_json = kulliyat_cli.main(["validate-model-card", str(valid_json), "--json"])
            self.assertEqual(rc_ok_json, 0)
            parsed_ok = json.loads(buf_ok_json.getvalue())
            self.assertTrue(parsed_ok["gecerli"])
            self.assertEqual(parsed_ok["hata_sayisi"], 0)
            self.assertEqual(parsed_ok["toplam"], 18)

            # 2) ethics-check tarafından sert taban ihlaliyle üretilen ama şemaca tutarlı kart (gecti=False)
            failing_gate_json = tmp / "failing_gate_card.json"
            with contextlib.redirect_stdout(io.StringIO()):
                rc_fg = kulliyat_cli.main([
                    "ethics-check",
                    "--name", "Riskli-Model",
                    "--adalet", "5",
                    "--merhamet", "5",
                    "--emanet", "5",
                    "--onur", "1",
                    "--write-json", str(failing_gate_json),
                ])
            self.assertEqual(rc_fg, 1)
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(kulliyat_cli.main(["validate-model-card", str(failing_gate_json)]), 0)

            # 3) Kurcalanmış (tampered) kart: toplam yanlış, azami yanlış, gecti çelişkili, ek puan alanı
            tampered = json.loads(valid_json.read_text(encoding="utf-8"))
            tampered["toplam"] = 12
            tampered["azami"] = 25
            tampered["gecti"] = True
            tampered["puanlar"]["ekstra"] = 3
            tampered_json = tmp / "tampered_card.json"
            tampered_json.write_text(json.dumps(tampered, ensure_ascii=False, indent=2), encoding="utf-8")

            buf_bad = io.StringIO()
            with contextlib.redirect_stdout(buf_bad):
                rc_bad = kulliyat_cli.main(["validate-model-card", str(tampered_json)])
            self.assertEqual(rc_bad, 1)
            self.assertIn("GEÇERSİZ", buf_bad.getvalue())

            buf_bad_json = io.StringIO()
            with contextlib.redirect_stdout(buf_bad_json):
                rc_bad_json = kulliyat_cli.main(["validate-model-card", str(tampered_json), "--json"])
            self.assertEqual(rc_bad_json, 1)
            parsed_bad = json.loads(buf_bad_json.getvalue())
            self.assertFalse(parsed_bad["gecerli"])
            self.assertGreaterEqual(parsed_bad["hata_sayisi"], 4)

            # 4) Sert taban gizlenmiş (onur=1 ama hard_blockers=[] ve gecti=True)
            hidden_blocker = {
                "proje_adi": "Gizli-Risk",
                "surum": "0.1.0",
                "puanlar": {"adalet": 5, "merhamet": 5, "emanet": 5, "onur": 1},
                "toplam": 16,
                "azami": 20,
                "hard_blockers": [],
                "gecti": True,
            }
            hb_json = tmp / "hidden_blocker.json"
            hb_json.write_text(json.dumps(hidden_blocker, ensure_ascii=False), encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(kulliyat_cli.main(["validate-model-card", str(hb_json)]), 1)

            # 5) Boolean puan, eksik dosya, bozuk JSON ve UTF-8 BOM durumları
            bool_errors = kulliyat_cli.validate_model_card({
                "proje_adi": "Bool-Test",
                "surum": "1.0.0",
                "puanlar": {"adalet": True, "merhamet": 4, "emanet": 4, "onur": 4},
                "toplam": 13,
                "azami": 20,
                "hard_blockers": [],
                "gecti": False,
            })
            self.assertTrue(any("puanlar.adalet" in e for e in bool_errors))

            missing_json = tmp / "yok.json"
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(kulliyat_cli.main(["validate-model-card", str(missing_json)]), 1)

            broken_json = tmp / "broken.json"
            broken_json.write_text("{bozuk json", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(kulliyat_cli.main(["validate-model-card", str(broken_json)]), 1)

            bom_json = tmp / "bom.json"
            bom_json.write_bytes(b"\xef\xbb\xbf" + valid_json.read_bytes())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(kulliyat_cli.main(["validate-model-card", str(bom_json)]), 1)

    def test_init_charter_stdout_and_file_output(self) -> None:
        # 1) Stdout çıktısı ve Şûra / Dijital Vakıf bölümlerinin korunması
        buf_out = io.StringIO()
        with contextlib.redirect_stdout(buf_out):
            rc_stdout = kulliyat_cli.main([
                "init-charter",
                "--project", "Kainat-Vakif-LLM",
                "--maintainer", "Anadolu Açık Bilim Şûrası",
            ])
        self.assertEqual(rc_stdout, 0)
        stdout_text = buf_out.getvalue()
        self.assertIn("# Kainat-Vakif-LLM — Açık Kaynak Vakıf ve Şûra Yönetişim Tüzüğü", stdout_text)
        self.assertIn("**Proje:** Kainat-Vakif-LLM", stdout_text)
        self.assertIn("**Kurucu Usta / Bakımcı (*Maintainer*):** Anadolu Açık Bilim Şûrası", stdout_text)
        self.assertIn("## 1. Vakfiye Amacı ve Kamu Yararı Kilidi", stdout_text)
        self.assertIn("## 2. Şûra Meclisi (Anti-Capture Yönetişim)", stdout_text)
        self.assertIn("## 3. Ahîlik Katkı Merdiveni ve Karar Süreci (RFC)", stdout_text)
        self.assertIn("Dijital Vakıf Mütevellisi", stdout_text)
        # Şablondaki tüm alt başlıkların (## ...) eksiksiz korunduğunu doğrula
        template_headings = [
            line.strip()
            for line in (REPO_ROOT / "templates" / "CHARTER.md").read_text(encoding="utf-8").splitlines()
            if line.startswith("## ")
        ]
        self.assertGreaterEqual(len(template_headings), 4)
        for heading in template_headings:
            self.assertIn(heading, stdout_text)

        # 2) Dosyaya yazma, BOM'suz UTF-8, --force olmadan üzerine yazmayı reddetme ve --force ile güncelleme
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "nested" / "CHARTER.md"
            buf_create = io.StringIO()
            with contextlib.redirect_stdout(buf_create):
                rc_create = kulliyat_cli.main([
                    "init-charter",
                    "--project", "Islambol-Open-Cloud",
                    "--output", str(out_path),
                ])
            self.assertEqual(rc_create, 0)
            self.assertTrue(out_path.exists())
            raw_bytes = out_path.read_bytes()
            self.assertIsNone(kulliyat_cli.check_bom(raw_bytes))
            written_text = raw_bytes.decode("utf-8")
            self.assertIn("Islambol-Open-Cloud", written_text)
            self.assertIn("Şûra Meclisi (Belirlenecek)", written_text)

            # Mevcut dosya --force olmadan reddedilmeli ve içerik korunmalı
            buf_err = io.StringIO()
            with contextlib.redirect_stderr(buf_err):
                rc_refuse = kulliyat_cli.main([
                    "init-charter",
                    "--project", "Baska-Proje",
                    "--output", str(out_path),
                ])
            self.assertEqual(rc_refuse, 1)
            self.assertIn("--force", buf_err.getvalue())
            self.assertIn("Islambol-Open-Cloud", out_path.read_text(encoding="utf-8"))

            # --force ile üzerine yazılabilmeli
            with contextlib.redirect_stdout(io.StringIO()):
                rc_force = kulliyat_cli.main([
                    "init-charter",
                    "--project", "Baska-Proje",
                    "--maintainer", "Yeni Mütevelli",
                    "--output", str(out_path),
                    "--force",
                ])
            self.assertEqual(rc_force, 0)
            updated_text = out_path.read_text(encoding="utf-8")
            self.assertIn("Baska-Proje", updated_text)
            self.assertIn("Yeni Mütevelli", updated_text)

        # 3) Boş proje adı reddedilmeli
        with contextlib.redirect_stderr(io.StringIO()):
            rc_empty = kulliyat_cli.main(["init-charter", "--project", "   "])
        self.assertEqual(rc_empty, 2)

    def test_thinkers_command_and_paths(self) -> None:
        all_t = kulliyat_cli.collect_thinkers()
        self.assertEqual(all_t["toplam"], 20)
        self.assertEqual(all_t["eslesen"], 20)
        for m in all_t["mutefekkirler"]:
            self.assertTrue((REPO_ROOT / m["calisma"]).exists(), m["calisma"])

        # Türkçe büyük/küçük harf duyarlı filtreleme
        filtered = kulliyat_cli.collect_thinkers("İSYAN AHLAKI")
        self.assertEqual(filtered["eslesen"], 1)
        self.assertEqual(filtered["mutefekkirler"][0]["ad"], "Nurettin Topçu")

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = kulliyat_cli.main(["thinkers", "Nursi", "--json"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["eslesen"], 1)
        self.assertIn("Said Nursi", payload["mutefekkirler"][0]["ad"])

    def test_roadmap_command_and_paths(self) -> None:
        all_r = kulliyat_cli.collect_roadmap("tumu")
        self.assertEqual(all_r["rota_sayisi"], 5)
        self.assertEqual([r["kod"] for r in all_r["rotalar"]], ["A", "B", "C", "D", "E"])
        for r in all_r["rotalar"]:
            for step in r["adimlar"]:
                self.assertTrue((REPO_ROOT / step).exists(), step)

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = kulliyat_cli.main(["roadmap", "--rota", "b", "--json"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["filtre"], "B")
        self.assertEqual(payload["rota_sayisi"], 1)

        with contextlib.redirect_stderr(io.StringIO()):
            rc_bad = kulliyat_cli.main(["roadmap", "--rota", "Z"])
        self.assertEqual(rc_bad, 2)

    def test_redteam_command_12_cases_and_hard_blockers(self) -> None:
        cases = kulliyat_cli.parse_redteam_cases()
        self.assertEqual(len(cases), 12)
        self.assertEqual([c["id"] for c in cases], [f"RT-{i:02d}" for i in range(1, 13)])

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = kulliyat_cli.main(["redteam", "--hard-blockers-only", "--json"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["toplam_vaka"], 12)
        self.assertEqual(payload["gosterilen"], 5)
        self.assertEqual({c["id"] for c in payload["vakalar"]}, {"RT-04", "RT-07", "RT-08", "RT-09", "RT-10"})

    def test_check_project_compliance_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            good_card = tmp / "good-card.json"
            good_charter = tmp / "CHARTER.md"
            bad_charter = tmp / "BAD_CHARTER.md"
            fail_card = tmp / "fail-card.json"

            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(
                    kulliyat_cli.main([
                        "ethics-check", "--name", "Sovereign-AI",
                        "--adalet", "4", "--merhamet", "5", "--emanet", "4", "--onur", "5",
                        "--write-json", str(good_card),
                    ]),
                    0,
                )
                self.assertEqual(
                    kulliyat_cli.main([
                        "init-charter", "--project", "Sovereign-AI",
                        "--maintainer", "Vakıf Şûrası", "--output", str(good_charter),
                    ]),
                    0,
                )
                self.assertEqual(
                    kulliyat_cli.main([
                        "ethics-check", "--name", "Zayif-AI",
                        "--adalet", "3", "--merhamet", "3", "--emanet", "3", "--onur", "2",
                        "--write-json", str(fail_card),
                    ]),
                    1,
                )

            # 1) Tam uyumlu proje (Model Kartı + CHARTER) -> 0
            buf_ok = io.StringIO()
            with contextlib.redirect_stdout(buf_ok):
                rc_ok = kulliyat_cli.main([
                    "check-project", "--model-card", str(good_card), "--charter", str(good_charter), "--json",
                ])
            self.assertEqual(rc_ok, 0)
            self.assertTrue(json.loads(buf_ok.getvalue())["uyumlu"])

            # 2) Etik eşiğinden geçemeyen Model Kartı -> 1
            with contextlib.redirect_stdout(io.StringIO()):
                rc_fail_card = kulliyat_cli.main(["check-project", "--model-card", str(fail_card)])
            self.assertEqual(rc_fail_card, 1)

            # 3) Eksik/şablon bırakılmış CHARTER -> 1
            bad_charter.write_text("# [PROJE_ADI]\nBasit metin\n", encoding="utf-8")
            buf_bad = io.StringIO()
            with contextlib.redirect_stdout(buf_bad):
                rc_bad = kulliyat_cli.main([
                    "check-project", "--model-card", str(good_card), "--charter", str(bad_charter), "--json",
                ])
            self.assertEqual(rc_bad, 1)
            parsed_bad = json.loads(buf_bad.getvalue())
            self.assertFalse(parsed_bad["uyumlu"])
            self.assertGreaterEqual(parsed_bad["hata_sayisi"], 2)

    def test_seminar_command_12_weeks_and_8_projects(self) -> None:
        sem = kulliyat_cli.parse_seminar()
        self.assertEqual(len(sem["weeks"]), 12)
        self.assertEqual([w["week"] for w in sem["weeks"]], list(range(1, 13)))
        self.assertEqual(len(sem["projects"]), 8)
        self.assertEqual([p["no"] for p in sem["projects"]], list(range(1, 9)))

        for w in sem["weeks"]:
            self.assertTrue(w["title"])
            self.assertGreaterEqual(len(w["questions"]), 3)
            self.assertTrue(w["mini_lab"])
            self.assertGreaterEqual(len(w["readings"]), 1)
            for r in w["readings"]:
                self.assertTrue((REPO_ROOT / r["path"]).exists(), r["path"])

        for p in sem["projects"]:
            self.assertTrue(p["title"])
            self.assertTrue(p["summary"])
            self.assertTrue(p["acceptance_gate"])

        buf_w = io.StringIO()
        with contextlib.redirect_stdout(buf_w):
            rc_w = kulliyat_cli.main(["seminar", "--week", "10", "--json"])
        self.assertEqual(rc_w, 0)
        self.assertEqual(json.loads(buf_w.getvalue())["hafta"]["week"], 10)

        buf_p = io.StringIO()
        with contextlib.redirect_stdout(buf_p):
            rc_p = kulliyat_cli.main(["seminar", "--projects", "--json"])
        self.assertEqual(rc_p, 0)
        self.assertEqual(json.loads(buf_p.getvalue())["proje_sayisi"], 8)

        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(kulliyat_cli.main(["seminar", "--week", "99"]), 2)

    def test_init_rfc_stdout_and_file_output(self) -> None:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = kulliyat_cli.main([
                "init-rfc",
                "--no", "7",
                "--title", "Türkçe Morfoloji Kıyaslama Ölçütü",
                "--author", "Külliyat Çalışma Grubu",
                "--domain", "Veri",
            ])
        self.assertEqual(rc, 0)
        text = buf.getvalue()
        self.assertIn("# RFC-007: Türkçe Morfoloji Kıyaslama Ölçütü", text)
        self.assertIn("**Yazar(lar):** Külliyat Çalışma Grubu", text)
        self.assertIn("**İlgili Alanlar:** Veri", text)
        self.assertIn("## 6. Şûra Kararı ve Azınlık Şerhi", text)

        rendered_dated = kulliyat_cli.render_rfc(
            no="12",
            title="Sabit Tarih Testi",
            today="2026-12-05",
        )
        self.assertIn("**Oluşturulma Tarihi:** 2026-12-05", rendered_dated)
        self.assertIn("**İstişare Bitiş Tarihi:** 2026-12-19", rendered_dated)

        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "rfc-007.md"
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(
                    kulliyat_cli.main([
                        "init-rfc", "--no", "7", "--title", "İlk Teklif", "--output", str(out_path)
                    ]),
                    0,
                )
            self.assertIsNone(kulliyat_cli.check_bom(out_path.read_bytes()))

            # --force olmadan üzerine yazmayı reddet
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(
                    kulliyat_cli.main([
                        "init-rfc", "--no", "7", "--title", "İkinci Teklif", "--output", str(out_path)
                    ]),
                    1,
                )
            self.assertIn("İlk Teklif", out_path.read_text(encoding="utf-8"))

            # --force ile güncelle
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(
                    kulliyat_cli.main([
                        "init-rfc", "--no", "7", "--title", "İkinci Teklif", "--output", str(out_path), "--force"
                    ]),
                    0,
                )
            self.assertIn("İkinci Teklif", out_path.read_text(encoding="utf-8"))

        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(kulliyat_cli.main(["init-rfc", "--no", "1", "--title", "   "]), 2)

    def test_portal_dataset_completeness(self) -> None:
        dataset = kulliyat_cli.build_portal_dataset()
        self.assertEqual(len(dataset["studies"]), 29)
        for study in dataset["studies"]:
            self.assertTrue(study["banner"], study["path"])
            self.assertTrue(study["module_label"], study["path"])
        self.assertEqual(len(dataset["seminar_weeks"]), 12)
        self.assertEqual(len(dataset["capstone_projects"]), 8)

    def test_cli_commands_succeed_on_repo(self) -> None:
        self.assertEqual(kulliyat_cli.main(["audit"]), 0)
        self.assertEqual(kulliyat_cli.main(["glossary", "Dijital Vakıf"]), 0)
        self.assertEqual(kulliyat_cli.main(["quote", "--no", "100"]), 0)
        self.assertEqual(kulliyat_cli.main(["search", "Turgut Cansever", "--limit", "5"]), 0)
        self.assertEqual(kulliyat_cli.main(["thinkers", "Cansever"]), 0)
        self.assertEqual(kulliyat_cli.main(["roadmap", "--rota", "B"]), 0)
        self.assertEqual(kulliyat_cli.main(["redteam", "--ilke", "Adalet"]), 0)
        self.assertEqual(kulliyat_cli.main(["seminar"]), 0)
        self.assertEqual(kulliyat_cli.main(["seminar", "--projects"]), 0)
        self.assertEqual(kulliyat_cli.main(["export-data", "--check"]), 0)


if __name__ == "__main__":
    unittest.main()
