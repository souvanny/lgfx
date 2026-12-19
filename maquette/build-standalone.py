#!/usr/bin/env python3
"""Génère index-standalone.html : index.html avec toutes les images de assets/ encodées dedans.

Usage : python3 build-standalone.py
"""
import base64
import json
import mimetypes
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
MARKER = "var ASSETS=null;"

assets = {}
for f in sorted(ASSETS.rglob("*")):
    if f.is_file():
        mime = mimetypes.guess_type(f.name)[0] or ("image/webp" if f.suffix == ".webp" else "application/octet-stream")
        assets[f.relative_to(ASSETS).as_posix()] = f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()

html = (ROOT / "index.html").read_text(encoding="utf-8")
if html.count(MARKER) != 1:
    raise SystemExit(f"Marqueur « {MARKER} » introuvable dans index.html")
html = html.replace(MARKER, "var ASSETS=" + json.dumps(assets, separators=(",", ":")) + ";")

out = ROOT / "index-standalone.html"
out.write_text(html, encoding="utf-8")
print(f"{out.name} : {len(assets)} images intégrées, {out.stat().st_size // 1024} Ko")
