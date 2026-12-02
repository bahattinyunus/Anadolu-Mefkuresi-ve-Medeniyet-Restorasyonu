#!/usr/bin/env python3
"""Anadolu Mefkuresi ve Medeniyet Restorasyonu — Külliyat Denetim, Arama ve İstatistik CLI Aracı."""

from __future__ import annotations

import argparse
import io
import json
import os
import random
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

# Windows konsollarında Türkçe UTF-8 çıktısını garanti altına al
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent
IGNORED_DIRS = {".git", "__pycache__", "node_modules"}

TR_LOWER_MAP = str.maketrans("Iİ", "ıi")


def tr_lower(text: str) -> str:
    """Türkçe I/İ duyarlı küçük harf dönüşümü."""
    return text.translate(TR_LOWER_MAP).lower()


def iter_markdown_files(root: Path = REPO_ROOT) -> list[Path]:
    """Depodaki tüm Markdown dosyalarını sıralı biçimde döndürür."""
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORED_DIRS)
        for fname in sorted(filenames):
            if fname.endswith(".md"):
                files.append(Path(dirpath) / fname)
    return sorted(files)


def iter_asset_files(root: Path = REPO_ROOT) -> list[Path]:
    """assets/ altındaki tüm görsel dosyalarını döndürür."""
    assets_dir = root / "assets"
    if not assets_dir.exists():
        return []
    return sorted(p for p in assets_dir.iterdir() if p.is_file())


def check_bom(raw: bytes) -> str | None:
    """UTF-8 veya UTF-16 BOM varlığını kontrol eder."""
    if raw.startswith(b"\xef\xbb\xbf"):
        return "UTF-8 BOM"
    if raw.startswith(b"\xff\xfe"):
        return "UTF-16 LE BOM"
    if raw.startswith(b"\xfe\xff"):
        return "UTF-16 BE BOM"
    return None


def cmd_audit(_args: argparse.Namespace) -> int:
    """Tüm Markdown ve görsel varlıklarını yapısal olarak denetler."""
    md_files = iter_markdown_files()
    assets = iter_asset_files()
    errors: list[str] = []
    warnings: list[str] = []
    total_links = 0

    for md in md_files:
        rel = md.relative_to(REPO_ROOT).as_posix()
        raw = md.read_bytes()
        bom = check_bom(raw)
        if bom:
            errors.append(f"[BOM] {rel}: {bom} tespit edildi.")
            continue

        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"[UTF-8] {rel}: Geçersiz UTF-8 bayt dizisi ({exc}).")
            continue

        # Kod bloğu dengesi kontrolü
        fences = re.findall(r"(?m)^```", text)
        if len(fences) % 2 != 0:
            errors.append(f"[FENCE] {rel}: Dengesiz kod bloğu sayısı ({len(fences)}).")

        # Mermaid düğüm etiketi parantez kontrolü
        for mb in re.finditer(r"(?s)```mermaid\s*(.*?)```", text):
            m_body = mb.group(1)
            for bad in re.finditer(r'\[[^"\]]*[()][^"\]]*\]', m_body):
                warnings.append(f"[MERMAID] {rel}: Tırnaksız parantezli etiket -> {bad.group(0)}")

        # Göreli link ve görsel kontrolü (kod blokları ve satır içi kod örnekleri hariç)
        stripped_text = re.sub(r"(?s)```.*?```", "", text)
        stripped_text = re.sub(r"`[^`\n]+`", "", stripped_text)
        for m in re.finditer(r"\]\(([^)]+)\)", stripped_text):
            raw_target = m.group(1).strip()
            target = raw_target.split("#", 1)[0].strip()
            if not target or re.match(r"^(https?://|mailto:)", target, re.IGNORECASE):
                continue
            total_links += 1
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"[LINK] {rel}: Kırık göreli bağlantı -> {raw_target}")

    # SVG XML kontrolü
    for asset in assets:
        if asset.suffix.lower() == ".svg":
            try:
                tree = ET.parse(asset)
                if not tree.getroot().tag.endswith("svg"):
                    errors.append(f"[SVG] {asset.relative_to(REPO_ROOT).as_posix()}: Kök etiket <svg> değil.")
            except ET.ParseError as exc:
                errors.append(f"[SVG] {asset.relative_to(REPO_ROOT).as_posix()}: XML ayrıştırma hatası ({exc}).")

    print(f"Denetlenen Markdown dosyası : {len(md_files)}")
    print(f"Denetlenen görsel varlık    : {len(assets)}")
    print(f"Denetlenen göreli bağlantı  : {total_links}")
    print(f"Uyarı sayısı                : {len(warnings)}")
    print(f"Hata sayısı                 : {len(errors)}")

    for w in warnings:
        print(f"  UYARI: {w}")
    for e in errors:
        print(f"  HATA : {e}", file=sys.stderr)

    if errors:
        return 1
    print("SONUÇ: Tüm yapısal kontroller, kod blokları, BOM ve bağlantılar temiz.")
    return 0


def collect_stats() -> dict[str, Any]:
    """Külliyat istatistiklerini hesaplar."""
    md_files = iter_markdown_files()
    assets = iter_asset_files()
    module_dirs = sorted(
        p.name for p in REPO_ROOT.iterdir() if p.is_dir() and re.match(r"^\d{2}-", p.name)
    )

    total_lines = 0
    total_words = 0
    total_quotes = 0
    per_module: dict[str, dict[str, int]] = {}

    for md in md_files:
        text = md.read_text(encoding="utf-8")
        lines = len(text.splitlines())
        words = len(re.findall(r"\S+", text))
        quotes = len(re.findall(r"(?m)^\s*(?:\d+\.\s*)?>\s", text))
        total_lines += lines
        total_words += words
        total_quotes += quotes

        rel_parts = md.relative_to(REPO_ROOT).parts
        bucket = rel_parts[0] if len(rel_parts) > 1 else "Kök / Topluluk"
        info = per_module.setdefault(bucket, {"dosya": 0, "satir": 0, "kelime": 0})
        info["dosya"] += 1
        info["satir"] += lines
        info["kelime"] += words

    glossary_path = REPO_ROOT / "04-Referans-ve-Kulliyat" / "Kavramlar-Sozlugu.md"
    glossary_terms = 0
    if glossary_path.exists():
        g_text = glossary_path.read_text(encoding="utf-8")
        glossary_terms = len(re.findall(r"(?m)^\|\s*\*\*[^*]+\*\*\s*\|", g_text))

    anthology_path = REPO_ROOT / "04-Referans-ve-Kulliyat" / "Alintilar-Antolojisi.md"
    anthology_entries = 0
    if anthology_path.exists():
        a_text = anthology_path.read_text(encoding="utf-8")
        anthology_entries = len(re.findall(r"(?m)^\d+\.\s*>", a_text))

    return {
        "modul_sayisi": len(module_dirs),
        "moduller": module_dirs,
        "markdown_dosyasi": len(md_files),
        "gorsel_sayisi": len(assets),
        "toplam_satir": total_lines,
        "toplam_kelime": total_words,
        "alinti_oz_satiri": total_quotes,
        "antoloji_kaydi": anthology_entries,
        "sozluk_kavrami": glossary_terms,
        "bolum_detaylari": per_module,
    }


def cmd_stats(args: argparse.Namespace) -> int:
    """Külliyat istatistiklerini yazdırır."""
    data = collect_stats()
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    print("=== ANADOLU MEFKURESİ KÜLLİYATI — İSTATİSTİKLER ===")
    print(f"Ana Modül Sayısı        : {data['modul_sayisi']}")
    print(f"Toplam Markdown Dosyası : {data['markdown_dosyasi']}")
    print(f"Görsel Banner Sayısı    : {data['gorsel_sayisi']}")
    print(f"Toplam Satır            : {data['toplam_satir']}")
    print(f"Toplam Kelime           : {data['toplam_kelime']}")
    print(f"Antoloji Kaydı          : {data['antoloji_kaydi']}")
    print(f"Sözlük Kavramı          : {data['sozluk_kavrami']}")
    print("\n--- Bölüm Dağılımı ---")
    for bucket, info in sorted(data["bolum_detaylari"].items()):
        print(f"  {bucket:<44} | {info['dosya']:>2} dosya | {info['satir']:>4} satır | {info['kelime']:>5} kelime")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    """Tüm Markdown dosyalarında anahtar kelime arar."""
    query = args.query.strip()
    if not query:
        print("Lütfen boş olmayan bir arama terimi girin.", file=sys.stderr)
        return 2

    needle = query if args.case_sensitive else tr_lower(query)
    hits = 0
    for md in iter_markdown_files():
        rel = md.relative_to(REPO_ROOT).as_posix()
        lines = md.read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(lines, start=1):
            hay = line if args.case_sensitive else tr_lower(line)
            if needle in hay:
                hits += 1
                snippet = line.strip()
                if len(snippet) > 130:
                    snippet = snippet[:127] + "..."
                print(f"{rel}:{idx}: {snippet}")
                if args.limit and hits >= args.limit:
                    print(f"\n(Limit {args.limit} eşleşmeye ulaşıldı.)")
                    return 0

    print(f"\nToplam eşleşme: {hits}")
    return 0


def parse_anthology() -> list[dict[str, str]]:
    """Alintilar-Antolojisi.md dosyasından numaralı alıntıları ayrıştırır."""
    anthology = REPO_ROOT / "04-Referans-ve-Kulliyat" / "Alintilar-Antolojisi.md"
    if not anthology.exists():
        return []
    text = anthology.read_text(encoding="utf-8")
    entries: list[dict[str, str]] = []
    current_theme = "Genel"
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            current_theme = line.lstrip("# ").strip()
        m = re.match(r"^(\d+)\.\s*>\s*(.+)$", line)
        if m:
            num = m.group(1)
            quote_line = m.group(2).strip()
            comment = ""
            if i + 1 < len(lines) and "**Şerh:**" in lines[i + 1]:
                comment = lines[i + 1].strip()
                i += 1
            entries.append(
                {
                    "no": num,
                    "tema": current_theme,
                    "metin": quote_line,
                    "serh": comment,
                }
            )
        i += 1
    return entries


def cmd_quote(args: argparse.Namespace) -> int:
    """Antolojiden rastgele veya numaralı/temalı alıntı gösterir."""
    entries = parse_anthology()
    if not entries:
        print("Alıntılar antolojisi bulunamadı veya boş.", file=sys.stderr)
        return 1

    filtered = entries
    if args.no is not None:
        filtered = [e for e in entries if e["no"] == str(args.no)]
    elif args.tema:
        t_low = tr_lower(args.tema)
        filtered = [e for e in entries if t_low in tr_lower(e["tema"])]

    if not filtered:
        print("Belirtilen ölçüte uygun alıntı bulunamadı.", file=sys.stderr)
        return 1

    chosen = filtered[0] if args.no is not None else random.choice(filtered)
    print(f"[{chosen['no']}] {chosen['tema']}")
    print(f"  {chosen['metin']}")
    if chosen["serh"]:
        print(f"  {chosen['serh']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kulliyat_cli.py",
        description="Anadolu Mefkuresi ve Medeniyet Restorasyonu Külliyat CLI Aracı",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_audit = sub.add_parser("audit", help="BOM, kod blokları, Mermaid, SVG ve göreli bağlantıları denetler.")
    p_audit.set_defaults(func=cmd_audit)

    p_stats = sub.add_parser("stats", help="Külliyat dosya, satır, kelime ve kavram istatistiklerini gösterir.")
    p_stats.add_argument("--json", action="store_true", help="Çıktıyı JSON formatında yazdır.")
    p_stats.set_defaults(func=cmd_stats)

    p_search = sub.add_parser("search", help="Tüm külliyatta metin araması yapar.")
    p_search.add_argument("query", help="Aranacak kelime veya ifade.")
    p_search.add_argument("--case-sensitive", action="store_true", help="Büyük/küçük harf duyarlı arama.")
    p_search.add_argument("--limit", type=int, default=40, help="Azami sonuç sayısı (varsayılan: 40, 0=sınırsız).")
    p_search.set_defaults(func=cmd_search)

    p_quote = sub.add_parser("quote", help="Alıntılar Antolojisinden bir alıntı getirir.")
    p_quote.add_argument("--no", type=int, help="Belirli alıntı numarası (1-100).")
    p_quote.add_argument("--tema", type=str, help="Tema başlığına göre filtrele.")
    p_quote.set_defaults(func=cmd_quote)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
